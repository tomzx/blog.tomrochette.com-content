---
title: OpenScience
created: 2026-12-05
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, automated-research, research-workbench, scientific-agents]
readability: 3
audience_notes: >
  Researchers and engineers choosing a local, model-agnostic workspace where an agent reads papers, writes code, and runs experiments on their files.
  Assumes you know what a research agent is and why a loop with no judge inside it puts the verification on you.
---

OpenScience is Synthetic Sciences' Apache-2.0 research agent with a workbench around it, a desktop app, browser workspace, and terminal command that reads the literature, writes and runs code, runs experiments, and writes up what it found with every step on the record.

**It is the category's widest attempt to put the whole research loop behind one model-agnostic workspace, and its README draws the line that matters: review sources, assumptions, code and outputs before relying on a scientific conclusion, because nothing inside the loop does that for you.**

## What it is

You describe the task in plain language, and a research agent plans, gathers evidence, runs code and experiments, and hands back results you can check.
It ships as a desktop app for macOS, Windows, and Linux, a browser workspace, and a terminal command (`npm install -g @synsci/openscience`, or `npx synsci` without installing), and it runs on your machine against your files.
The tools are a shell, Python and R kernels, notebooks, a file system with explicit read and write grants, and remote compute on Modal, SSH hosts, or Slurm and PBS clusters, approved before a remote job runs.
Hundreds of bundled skills (the site counts 371 across biology, chemistry, physics, ML, and writing) and connectors to databases such as ChEMBL, UniProt, PubMed, and arXiv give the agent its scientific reach.
The lead agent hands bounded work to workers in parallel and keeps the synthesis and the final say, and a `/plan` command agrees the method before anything executes.
Models are your choice: your own API keys, a supported subscription sign-in, a local model through Ollama, LM Studio, or another endpoint, or Ace, the managed pay-as-you-go option.
The repository is synthetic-sciences/openscience, created 2026-07-03, and the site names Y Combinator as its backer.

## Status

**Active.**
Last pushed 2027-01-01.
Issues and pull requests still being opened: 13 open (2 issues and 11 pull requests by the search API), as of 2027-01-01.
Latest release v2.0.157, published 2026-12-25.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=synthetic-sciences/openscience&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=synthetic-sciences/openscience&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=synthetic-sciences/openscience&type=date&legend=top-left" />
</picture>

## Strengths

- Every step is visible: a turn reads as what the agent thought, searched, ran, and wrote, then the answer, so the trace is the audit trail.
- Model-agnostic with a local route, so the work can stay on your keys or on a model on your machine.
- Scientific reach as tools rather than prompts, with connectors to ChEMBL, UniProt, PubMed, and arXiv beside the bundled skills.
- Compute where a laptop falls short, on Modal, SSH hosts, or a scheduler cluster, with an approval step before a long job starts.
- A single turn from a script (`openscience run`) makes it callable from a pipeline.

## Cautions

- No judge inside the loop: the README puts verification on you, and a critique pass is another model reading.
- The benchmark story is the vendor's: its Benchmark page ranks OpenScience first on Terminal-Bench Science and on an OpenScience Bench of its own naming, and the one community question about usefulness has no answer.
- A skill describes a procedure, not an installed tool, so a substantial task can stall on a missing dependency.
- The BioNeMo adapters are experimental, need your own NVIDIA key, and run under NVIDIA's terms.
- The managed layers (Ace, subscription sign-in, the included free models) move the model call to a vendor, and the site does not say in its landing copy which model a free run uses.
- The top two contributors hold about a thousand of the commits, and the release count (v2.0.156 after five months) means the surface moves weekly.

## Pricing

Free and Apache-2.0.
A local run costs your own model usage, through your own keys, a supported subscription, or a local model.
Ace, the managed option, takes a $20 pay-as-you-go balance and settles each request at the provider's reported cost, with direct routes adding no fee and OpenRouter funding fees included in wallet rates (as of 2026-12-07, unchanged from 2026-12-05).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-05 | Ace | read at a $20 pay-as-you-go balance, each request settling at the provider's reported cost, at the note's creation | https://openscience.sh/ace |

## Compared to

- [OpenResearch](../openresearch/index.md): alphaXiv's local-first workspace that turns coding agents into research agents with an experiment tree; choose it to drive the loop through coding-agent subscriptions, and OpenScience when you want a packaged desktop and browser workbench with scientific connectors.
- [Local Deep Research](../local-deep-research/index.md): the literature tier alone, a search loop over arXiv, PubMed, and your own index; choose it for a cited answer, and OpenScience when the task needs code and experiments.
- [DeepAnalyze](../deepanalyze/index.md): a trained 8B model that runs the data-science loop; choose it for one downloadable model, and OpenScience for a workbench over any model.

## Bottom line

**Recommended for scientists who want one local workspace where a model they choose reads, codes, and runs experiments under their eyes. Not for anyone who wants a judged result: nothing inside the loop verifies the science, and the README says so.**

## Changes

- 2026-12-05 - Created.
- 2026-12-07 - Rotation re-verification: every cited URL re-fetched and live, the push record made precise (the default branch last committed 2026-12-03, the 2026-12-06 pushes on side branches), the open count restated as 11 issues and pull requests by the repository API (2 issues and 9 pull requests), and the Ace terms re-read unchanged.
- 2026-12-11 - Volatile re-verification: the 2026-12-11 push read through the events API as side-branch pull-request traffic (three opened, one closed on December 11 morning) with the default branch still at December 3, the repository-API open count restated at 13; v2.0.154 still the latest release.
- 2026-12-14 - Volatile re-verification: recorded the December 13-14 batch (the workspace pulling in side chat, background tasks, account usage, and desktop browsing, research search narrowed to Firecrawl and Exa only, model routes refreshed for GPT-6.3 Astra, Terra, Luna, and GLM 5.4, Grok device sign-in, the workspace and API under a URL prefix, and the per-pull-request performance harness), the default branch moved to December 14 at 82 commits since the release, and the open count re-read at 1 (one issue and no pull requests by the search API, against 11 on December 12); v2.0.154 still the latest release.
- 2026-12-15 - Volatile re-verification: the December 15 formula-rendering commit (#1194) recorded, the push date and the since-release commit count moved to 83, and the open counts restated (2 by the repository API, 1 issue and 1 pull request by the search API).
- 2026-12-16 - Recorded the v2.0.155 release (published 08:27 UTC December 16), which shipped the 83 commits the December 5-15 refreshes read as unreleased, with the toolbar-menu fix (#1198) its first commit past the release, the open counts restated (3 by the repository API, 1 issue and 1 pull request by the search API), and the caution's release count moved to v2.0.155.
- 2026-12-17 - Recorded the v2.0.156 release (published 10:25 UTC December 16, its notes shipping the #1198 to #1200 batch the v2.0.155 record read past that release) with the two commits after it unreleased (#1201, #1202), the open count re-read at 2 (1 issue and 1 pull request by the search API), and the caution's release count moved to v2.0.156.
- 2026-12-18 - Rotation re-verification with the December 18 push recorded: every cited URL re-fetched and live, the site claims spot-checked (the 371 skills count, the Y Combinator badge, the Ace $20 balance, and the benchmark page's numbers), and the README caution's quote aligned to the page's exact comma; the pushed_at reading and the open counts restated per the Status paragraph.
- 2026-12-20 - Volatile re-verification: recorded the December 20 commit (the backend suite made to pass reliably with the three app fixes it exposed, #1213) as unreleased past v2.0.156, the push date moved to December 20, and the open counts restated (13 by the repository API, 2 issues and 11 pull requests by the search API).
- 2026-12-22 - Volatile re-verification: recorded the December 20 afternoon and December 21 batch (past-session recall #1214, sectioned PDF reading with compaction-safe long sessions #1215, and ruled-out approaches recorded in compaction summaries #1218) as unreleased past v2.0.156, the push date moved to December 21, and the open counts restated (18 by the repository API, 4 issues and 14 pull requests by the search API).
- 2026-12-23 - Volatile re-verification: recorded the December 23 batch of five unreleased commits past v2.0.156 (the MCP plain-HTTP opt-in #1220, the Compute changes-file collapse and local-job count #1223, the fork's provider-cache reuse #1221, the sandbox double-mount fix #1222, and the skills placeholder-install removal with the SciPy CWT replacement #1219) and the open counts restated (11 by the repository API, 1 issue and 10 pull requests by the search API).
- 2026-12-25 - Volatile re-verification: recorded the December 23 late and December 24 commits (the FrontierML benchmark link #1225, the Grok sign-in availability docs #1211, and the git file and branch names never read as command options #1226) as unreleased past v2.0.156, the push date moved to December 24, and the open counts restated (13 by the repository API, 1 issue and 12 pull requests by the search API, against 1 and 10 on December 23).
- 2026-12-26 - Volatile re-verification: recorded v2.0.157 (published 14:42 UTC December 25 on commit 643a1c4) shipping the December 20-25 unreleased stretch with two recorded fixes outside its notes' list, the pushed_at read as side-branch traffic past the release commit, the open counts restated (12 by the repository API, 1 issue and 11 pull requests by the search API, against 1 and 12 on December 25), and the matrix Surface cell moved to v2.0.157.
- 2026-12-27 - Volatile re-verification: recorded the December 27 batch (per-run sandbox path flags #1233 and the one-transcript recall search #1228), both unreleased past v2.0.157, and the open counts restated (10 by the repository API, 1 issue and 9 pull requests by the search API, against 1 and 11 on December 26).
- 2026-12-28 - Volatile re-verification: the 2026-12-28 pushed_at read as branch traffic with no commit and no push event behind it (main ends at the December 27 batch), and the open counts restated (13 by the repository API, 3 issues and 10 pull requests by the search API, against 1 and 9 on December 27), with v2.0.157 still the latest release.
- 2026-12-30 - Volatile re-verification: recorded the December 29-30 batch (the Windows lock-file wait #1241, the sidebar-menu and draft-rename fix #1238, and the skill install-command removal #1234), all unreleased past v2.0.157, and the push date moved to December 30, with the open counts unchanged (13 by the repository API, 3 issues and 10 pull requests by the search API).
- 2027-01-01 - Volatile re-verification: recorded the December 30 evening through January 1 batch (the AI SDK 6 migration #1239, the headless-run wait #1243, the mid-turn message fix #1245, and the settings, session, skill, and Windows-test fixes through #1255), all unreleased past v2.0.157, and the push date moved to January 1, with the open counts restated (13 by the repository API, 2 issues and 11 pull requests by the search API, against 3 and 10 on December 30).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [OpenResearch](../openresearch/index.md) - the local-first workspace over coding agents, the nearest neighbor in surface
- [Local Deep Research](../local-deep-research/index.md) - the literature-only loop when the task is a cited answer
- [DeepAnalyze](../deepanalyze/index.md) - the trained-model alternative for the data-science loop
- [GPT Researcher](../gpt-researcher/index.md) - the web-research baseline when the question needs no experiments
- [Automated research](../_index.md) - the category index

## References

- https://api.github.com/search/issues?q=repo:synthetic-sciences/openscience+type:issue+state:open - the open-issue and pull-request searches behind the Status counts (fetched 200 through the authenticated API, 2026-12-18)
- https://api.github.com/repos/synthetic-sciences/openscience - repository: created 2026-07-03, pushed dates, open counts, Apache-2.0, default branch main (fetched 200 through the authenticated API, 2026-12-05 and 2026-12-07)
- https://api.github.com/repos/synthetic-sciences/openscience/readme - the README: the three surfaces, tools, skills and connectors, compute approval, model options, and the review caution (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/synthetic-sciences/openscience/license - the Apache License 2.0 text (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/synthetic-sciences/openscience/contributors?per_page=100 - 23 contributors: ishaan1124 at 587 commits, aayambansal at 414, dependabot at 56 (fetched 200 through the authenticated API, 2026-12-05)
- https://openscience.sh - the product site: Y Combinator backing, the free-model and own-key options, and the 371 skills and database counts (fetched 200, 2026-12-05)
- https://openscience.sh/benchmark - the vendor's benchmark page: the #1 scientific agent claim and its four leaderboard numbers (fetched 200, 2026-12-05)
- https://hn.algolia.com/api/v1/search?tags=comment,story_48786827&hitsPerPage=60 - the thread's single comment, asking whether any scientist can speak to its usefulness (fetched 200, 2026-12-05)
