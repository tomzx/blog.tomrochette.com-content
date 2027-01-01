---
title: OpenScience
created: 2026-12-05
updated: 2027-01-01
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

Active: 4,474 stars and 559 forks as of 2026-12-05, created 2026-07-03, default branch last committed 2026-12-16 (the v2.0.155 release commit at 08:26 UTC and the toolbar-menu page-visibility fix, #1198, after formula rendering on December 15 (#1194, square roots, labelled arrows, and braces drawn in formulas) and the December 13-14 workspace batch on main: side chat, background tasks, account usage, and desktop browsing pulled into the workspace, #1175, side tabs, an account switch, and a simplified workspace browser, #1174, research search narrowed to Firecrawl and Exa only, #1173, research pages saved in the browser with tab navigation and sign-in handoffs, #1171, model routes refreshed for GPT-6.3 Astra, Terra, Luna, and GLM 5.4, #1168, Grok device sign-in for registered installations, #1170, the workspace and API served under a URL prefix, #1169, and a per-pull-request performance timing harness with streamed-reply and focus fixes, #1176 to #1179, after the December 12 provider batch on main: ChatGPT sign-in models read from Codex's list with the models a route refuses hidden, #1161, the model menu filtered by access with a ChatGPT subscription section and a clearer Subagents save, #1162, and wallet models coming from Ace's catalog, #1163) with the repository pushed 2026-12-16, 2 open issues and pull requests by the repository API as of 2026-12-17 (1 issue and 1 open pull request by the search API, against 3 on December 16), and a release train at v2.0.155 (published 08:27 UTC December 16, 2026), which shipped the 83 default-branch commits since v2.0.154 the earlier refreshes read as unreleased: the December 1-3 batch (named session reviewers, Zotero reference import, Slack-launched bounded research, scheduled tasks on a persistent host, and a scoped GitHub App for task commits) beside the browser and workspace work its notes headline (the built-in browser in development, reading pages, comparing passages, and copying screenshot regions, bookmarks, excerpts, and restored tabs kept in separate browser profiles, dynamic subagent model selection, and a complete sample project runnable without connecting data or a model), with one commit past the release, and v2.0.154 (November 28, 2026) four weeks after v2.0.153 before it, its notes adding GPT-6.2 Astra, GPT-6.2 Sol, Claude Fable 5.2, Claude Sonnet 5.5, Claude Haiku 5.5, and Kimi K3.1 Pro to the model picker and CLI.
Twenty-three contributors appear in the list, the top two holding 587 and 414 commits and the dependency bot third at 56.
The footprint is launch write-ups and one unanswered question: Hacker News carries a 13-point story of 2026-07-04 from a submitter outside the repository's contributor list, whose single comment asks whether any scientist can speak to its usefulness, and a 2-point story of 2026-10-31.
A web search on 2026-12-05 returned trade write-ups from launch week (MarkTechPost, AlphaSignal, snackonai) and no independent evaluation, while the site's own Benchmark page (September 2026) claims the #1 scientific agent at 75.7 percent on Terminal-Bench Science, 71.4 percent on Terminal-Bench 4.0 science, 82.2 on BiomniBench-DA, and 47.3 percent on its own OpenScience Bench.
The README carries its own limits: a skill describes a procedure and does not mean every tool or service it references is installed, and the ten NVIDIA BioNeMo adapters are experimental and need your own key.

v2.0.156 then shipped the three-pull-request batch (#1198 to #1200) the v2.0.155 record read as its first commits past that release: published 10:25 UTC December 16 on the release commit, its notes carrying the Core lines (Customize and Skills simplified with Settings navigation preserved, #1199, and pages kept visible under the toolbar menu, #1198) and the App line (tool setup opening directly with phone controls aligned, #1200); two commits after it stay unreleased (the toolbar-dropdown page visibility follow-up #1201 and the desktop secret-scanner test false positive #1202), as of 2026-12-17.

The 2026-12-18 pushed_at carries no default-branch commit (the newest stays the #1202 test fix at 13:39 UTC December 16): the events API reads it as the December 18 dependency-bot pull-request batch (the build(deps) bump pull requests opened from 04:13 UTC) beside a documentation pull request on Grok sign-in availability (11:35 UTC) and a fork; the open count restated at 11 issues and pull requests by the repository API (2 issues and 9 pull requests by the search API, against 1 issue and 1 pull request on December 17), and v2.0.156 stays the latest release, as of 2026-12-18.

The December 20 commit makes the backend suite pass reliably, with the three app fixes it exposed (#1213), unreleased past v2.0.156; the open counts restated at 13 issues and pull requests by the repository API as of 2026-12-20 (2 issues and 11 pull requests by the search API, against 2 and 9 on December 18).

The December 20 afternoon and December 21 batch adds three unreleased commits past v2.0.156 (a project's past sessions looked up in recall, #1214, PDFs read in sections with long sessions kept intact through compaction, #1215, and compaction recording ruled-out approaches in the summary, #1218); the open counts restated at 18 issues and pull requests by the repository API as of 2026-12-22 (4 issues and 14 pull requests by the search API, against 2 and 11 on December 20).

The December 23 batch adds five unreleased commits past v2.0.156 (a remote MCP connector opting in to plain HTTP on container hosts, #1220, changed files collapsed with local jobs counted in Compute, #1223, a fork reusing its origin's provider cache, #1221, no second mount on paths the /usr runtime mount provides, #1222, and the PyPI placeholder installs removed with the removed SciPy CWT replaced, #1219); the open counts restated at 11 issues and pull requests by the repository API as of 2026-12-23 (1 issue and 10 pull requests by the search API, against 4 and 14 on December 22).

The December 23 late and December 24 commits add three unreleased commits past v2.0.156 (OpenScience benchmarks linking FrontierML, #1225, the Grok sign-in availability clarified in docs, #1211, and git never reading a file or branch name as a command option, #1226); the open counts restated at 13 issues and pull requests by the repository API as of 2026-12-25 (1 issue and 12 pull requests by the search API, against 1 and 10 on December 23).

v2.0.157 then shipped that stretch: published 14:42 UTC December 25 on commit 643a1c4, its Core, Website, and Docs notes listing the December 20-25 lines from the dropdown-visibility fix (#1201) through the large-git-output read (#1232), with the recorded #1202 secret-scanner test fix and #1229 provider-credit naming outside the notes' list and nothing claimed about the package contents beyond them; the 2026-12-26 pushed_at reads as side-branch pushes (feat/sandbox-git-protection) beside comment and pull-request events, with main ending at the release commit; the open counts restated at 12 issues and pull requests by the repository API as of 2026-12-26 (1 issue and 11 pull requests by the search API, against 1 and 12 on December 25).
The December 27 batch adds two unreleased commits past v2.0.157 (sandbox paths scoped to a single run through --sandbox-read, --sandbox-read-write, and --sandbox-hide, #1233, and recall searching and opening past sessions through one transcript, #1228); the open counts restated at 10 issues and pull requests by the repository API as of 2026-12-27 (1 issue and 9 pull requests by the search API, against 1 and 11 on December 26).
The 2026-12-28 pushed_at carries no default-branch commit (main ends at the December 27 batch) and no push event for the move in the events feed, the branch-traffic reading; the open counts restated at 13 issues and pull requests by the repository API as of 2026-12-28 (3 issues and 10 pull requests by the search API, against 1 and 9 on December 27), with v2.0.157 still the latest release.
The December 29-30 batch adds three unreleased commits past v2.0.157 (storage waiting for lock files Windows is still deleting, #1241, sidebar menus preserved and drafts renamed when session details arrive late, #1238, and skill install commands that name packages removed, #1234); the open counts restated at 13 issues and pull requests by the repository API as of 2026-12-30 (3 issues and 10 pull requests by the search API, unchanged from December 28), with v2.0.157 still the latest release.
The December 30 evening through January 1 batch adds unreleased commits past v2.0.157 (the AI SDK 6 migration with its high-severity dependency advisories addressed, #1239, headless runs limited, messaged, and waited on, #1243, messages answered while a turn or shell command runs, #1245, the settings list fitting a low window again, #1246, crash-left sessions continued or closed, #1247, events kept that arrive before an older reply, #1249, five older faults repaired from the Windows tests, #1253, each /skill of a request tried once, #1254, and a skill folder saved for the open project, #1255); the open counts restated at 13 issues and pull requests by the repository API as of 2027-01-01 (2 issues and 11 pull requests by the search API, against 3 and 10 on December 30), with v2.0.157 still the latest release.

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

## See also

- [OpenResearch](../openresearch/index.md) - the local-first workspace over coding agents, the nearest neighbor in surface
- [Local Deep Research](../local-deep-research/index.md) - the literature-only loop when the task is a cited answer
- [DeepAnalyze](../deepanalyze/index.md) - the trained-model alternative for the data-science loop
- [GPT Researcher](../gpt-researcher/index.md) - the web-research baseline when the question needs no experiments
- [Automated research](../_index.md) - the category index

## References

- https://api.github.com/repos/synthetic-sciences/openscience/events?per_page=12 - the December 11 push read as side-branch pull-request traffic with no default-branch event (fetched 200 through the authenticated API, 2026-12-11)

- https://api.github.com/repos/synthetic-sciences/openscience/releases/tags/v2.0.155 - the v2.0.155 notes (published 08:27 UTC December 16): the browser, workspace, and provider work that shipped the December 5-16 batch (fetched 200 through the authenticated API, 2026-12-16)
- https://api.github.com/repos/synthetic-sciences/openscience/commits?since=2026-12-15T00:00:00Z&per_page=30 - the release commit and the #1198 fix past it, newest 09:20 UTC December 16 (fetched 200 through the authenticated API, 2026-12-16)
- https://api.github.com/repos/synthetic-sciences/openscience/releases/tags/v2.0.156 - the v2.0.156 notes (published 10:25 UTC December 16): the Core and App lines shipping the #1198 to #1200 batch (fetched 200 through the authenticated API, 2026-12-17)
- https://api.github.com/repos/synthetic-sciences/openscience/commits?since=2026-12-16T08:30:00Z&per_page=10 - the v2.0.156 release commit and the two commits past it (#1201, #1202), newest 13:39 UTC December 16 (fetched 200 through the authenticated API, 2026-12-17)
- https://api.github.com/repos/synthetic-sciences/openscience/events?per_page=30 - the 2026-12-18 pushed_at read as the dependency-bot pull-request batch (the build(deps) bumps opened from 04:13 UTC December 18) beside the Grok sign-in documentation pull request and a fork, with no default-branch event (fetched 200 through the authenticated API, 2026-12-18)
- https://api.github.com/search/issues?q=repo:synthetic-sciences/openscience+type:issue+state:open - 2 open issues behind the December 18 count, with the pull-request query returning 9 (fetched 200 through the authenticated API, 2026-12-18)

- https://api.github.com/repos/synthetic-sciences/openscience - repository: 4,474 stars, 559 forks, 11 open issues, created 2026-07-03, pushed 2026-12-06 (side branches, the default branch's newest commit 2026-12-03), 11 open issues and pull requests (2 issues, 9 pull requests, read 2026-12-07), Apache-2.0, default branch main (fetched 200 through the authenticated API, 2026-12-05 and 2026-12-07)
- https://api.github.com/repos/synthetic-sciences/openscience/readme - the README: the three surfaces, tools, skills and connectors, compute approval, model options, and the review caution (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/synthetic-sciences/openscience/license - the Apache License 2.0 text (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/synthetic-sciences/openscience/releases?per_page=2 - the v2.0.154 (2026-11-28) and v2.0.153 (2026-10-30) notes; v2.0.154 adds the GPT-6.2, Claude 5.x, and Kimi K3.1 Pro models to the picker (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/synthetic-sciences/openscience/contributors?per_page=100 - 23 contributors: ishaan1124 at 587 commits, aayambansal at 414, dependabot at 56 (fetched 200 through the authenticated API, 2026-12-05)
- https://openscience.sh - the product site: Y Combinator backing, the free-model and own-key options, and the 371 skills and database counts (fetched 200, 2026-12-05)
- https://openscience.sh/benchmark - the vendor's benchmark page: the #1 scientific agent claim and its four leaderboard numbers (fetched 200, 2026-12-05)
- https://openscience.sh/ace - Ace: the $20 pay-as-you-go balance, per-request settlement at the provider's reported cost, and the auto-reload terms (fetched 200, 2026-12-05)
- https://hn.algolia.com/api/v1/search?query=OpenScience%20workbench%20scientific%20research&tags=story - the two-story footprint: the 13-point 2026-07-04 story with one comment and a 2-point 2026-10-31 story (fetched 200, 2026-12-05)
- https://hn.algolia.com/api/v1/search?tags=comment,story_48786827&hitsPerPage=60 - the thread's single comment, asking whether any scientist can speak to its usefulness (fetched 200, 2026-12-05)
