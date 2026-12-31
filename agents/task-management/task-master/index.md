---
title: Task Master
created: 2026-08-27
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, task-management, task-tracking, mcp]
readability: 3
audience_notes: >
  Engineers who used claude-task-master in 2025 or are choosing a PRD-to-tasks pipeline now and need to know what the Hamster deal changed.
  Assumes you know what an MCP server is and what a Commons Clause does to "open source".
---

Task Master (repo claude-task-master, package `task-master-ai`) is Eyal Toledano's AI task-management system that parses a PRD into dependency-chained tasks and drives agents through them; it became the engine of Hamster's commercial product in 2026 and its open-source repo has been quiet since April.

**The most-installed task manager of the agent era chose productization over community, and its quiet repository is what a successful OSS-to-commercial handoff looks like from the outside: founders win, users keep the old binary, and the license quietly stops being open source.**

## What it is

An MCP server plus CLI that turns a product requirements document into tasks with dependencies, complexity analysis, and expansion commands (`parse-prd`, `expand`, `next`), designed to slot into Cursor, Claude Code, Windsurf, and any MCP-speaking client.
The method is PRD-first: write the document, let the system decompose it, then feed agents one dependency-ready task at a time.
Since the commercialization it is also "Taskmaster", a Hamster product (Wheel Go Fast, Inc., with Ralph Khreish), documented at [docs.task-master.dev](https://docs.task-master.dev/); Hamster's Taskmaster product page was removed from tryhamster.com by 2026-12-16 as the company pivoted its site to Hamster OSS, with the page surviving in a [2026-10-18 archive](https://web.archive.org/web/20261018083456/https://tryhamster.com/research/taskmaster).

## Status

Open-source repo quiet, commercial product alive, usage still enormous.
28,222 stars as of 2026-10-14 and 2,647 forks as of 2026-12-31 (the largest raw numbers in this category), but main has been quiet since its newest commit of 2026-04-23 (the pushed_at reads of 2026-12-02 and 2026-12-15 landed off main, and pushed_at still reads 2026-12-15) and the last release (0.43.1) on 2026-03-31, while npm read 65,315 downloads over the trailing month to 2026-12-27.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=eyaltoledano/claude-task-master&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=eyaltoledano/claude-task-master&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=eyaltoledano/claude-task-master&type=date&legend=top-left" />
</picture>

The [LICENSE](https://github.com/eyaltoledano/claude-task-master/blob/main/LICENSE) is now MIT with a Commons Clause Condition v1.0 covering the whole repo and package, which prohibits selling the software and makes it non-OSI.
Hamster's Taskmaster product page, moved in the fall from /product/taskmaster to /research/taskmaster, headlined "Open source. Always. Taskmaster is MIT licensed. Read the code, contribute, fork it.", a claim the repository's license file does not support as stated; the page was removed from tryhamster.com by 2026-12-16 and the claim survives in the [2026-10-18 archive](https://web.archive.org/web/20261018083456/https://tryhamster.com/research/taskmaster).
Development energy has visibly moved to Hamster, whose site now sells Hamster OSS, a hosted team workspace with an MCP server, with no Taskmaster product page left.

## Strengths

- The PRD-to-dependency-graph pipeline remains the most complete implementation of document-first task generation.
- Two years of community content, tutorials, and integrations exist for it, more than every rival here combined.
- MCP-native, so it drops into any modern client without glue.
- The commercial successor means the method has funding and a roadmap, unlike orphaned rivals.

## Cautions

- The open-source repo has been untouched since late April; bugs you file there are not the company's queue.
- Commons Clause means it is source-available, not open source; corporate policy reviews will notice.
- Your task graph now follows Hamster's product decisions, a lock-in beads and Backlog.md do not have.
- The free tier's terms (1 creator, 10 briefs) tell you where the paid wall sits.

## Pricing

The CLI and MCP server: free under Commons Clause terms.
Hamster the product: the creator tiers are gone from tryhamster.com; the site now sells Hamster OSS hosted instances, Micro at $9 per month (1 shared vCPU, 1 GiB) through Small $129, Medium $259, and Large $519 per month, with usage add-ons (sandbox CPU at $0.05 per vCPU-hour, cloud storage at $0.05 per GiB-month, platform-funded inference at $0.15 per million tokens), as of 2026-12-16.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | Hamster | Baseline: Free (1 creator, 10 briefs), Team $40/creator/mo, Enterprise $200/creator/mo; the CLI and MCP server stay free under Commons Clause. | [tryhamster.com/pricing](https://tryhamster.com/pricing) |
| 2026-12-16 | Hamster | Creator tiers removed from the site in the Hamster OSS pivot; instance plans introduced (Micro $9/mo, Small $129/mo, Medium $259/mo, Large $519/mo) with usage pricing for sandbox CPU, storage, and inference. | [tryhamster.com/pricing](https://tryhamster.com/pricing) |

## Compared to

- [beads](../beads/index.md): graph tracker, true MIT, no vendor; choose it when the method must outlive any company.
- [Backlog.md](../backlog-md/index.md): markdown-native with human review gates; choose it when oversight beats pipeline automation.
- [GitHub Spec Kit](../../spec-driven-development/spec-kit/index.md): process templates with no runtime to buy; choose it when the spec, not the tracker, is the product.

## Bottom line

**Recommended if you are already on Task Master and happy: the binary works and npm still installs it.**
I would not standardize new work on the Commons-Clause repo while its future is a commercial product's roadmap.
For new setups, the choice is beads for multi-agent state or Backlog.md for human review, and this note exists partly as the cautionary record of the third path.

## Changes

- 2026-08-27 - Created in the Task management category seed, recording the Hamster productization, the quiet repo, and the Commons Clause license.
- 2026-08-30 - Added the missed Hamster Enterprise tier at $200 per creator per month.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-27 - Re-confirmed the quiet repo (last release 0.43.1, March 2026) and the Hamster tiers; counts refreshed.
- 2026-10-06 - Recorded the gap between Hamster's product page, which still markets Taskmaster as MIT licensed and forkable, and the repository license carrying the Commons Clause; refreshed counts (28,160 stars).
- 2026-10-07 - Added the eyaltoledano/claude-task-master star history chart to the Status section.
- 2026-10-13 - Recorded the pricing page's newly stated Team annual option ($400 per creator per year) beside the unchanged monthly tiers, with the as-of refreshed to 2026-10-14.
- 2026-10-23 - Rotation re-verification with every cited URL re-fetched live (repository, API, releases, LICENSE, both Hamster pages, docs, npm): the repo stays quiet since April 2026, the Commons Clause license and the product page's MIT claim are unchanged, Hamster's tiers are unchanged, and npm eased to 69,470 downloads last month.
- 2026-10-28 - Rotation re-verification with every cited URL re-fetched live (repository, API, releases, LICENSE, both Hamster pages, docs, npm): all claims confirmed, the repo still quiet since April 2026, Hamster's tiers unchanged (Free 10 briefs, Team $40 per creator per month or $400 per year, Enterprise $200), and npm eased further to 58,553 downloads over the trailing month to 2026-10-28.
- 2026-11-07 - Rotation re-verification with every cited URL re-fetched live (repository, API, releases, LICENSE, both Hamster pages, docs, npm): all claims confirmed, the repo still quiet since April 2026, 0.43.1 still the newest release, the Commons Clause license unchanged, Hamster's tiers unchanged, the product page's "MIT licensed" claim persisted through its move to the /research/taskmaster path, and npm eased to 49,480 downloads over the trailing month to 2026-11-07.
- 2026-11-13 - Rotation re-verification with every cited URL re-fetched live (repository API, releases, LICENSE, both Hamster pages, docs, npm): all claims confirmed again, the repo still quiet since April 2026, 0.43.1 still the newest release, the license and the product page's "MIT licensed" claim unchanged, Hamster's tiers unchanged, and npm read 54,758 downloads over the trailing month to 2026-11-13.
- 2026-11-22 - Rotation re-verification with every cited URL re-fetched live (repository, API, releases, LICENSE, both Hamster pages, docs, npm): all claims confirmed again, the repo still quiet since April 2026, 0.43.1 still the newest release, the Commons Clause license and the product page's "Open source. MIT licensed. fork it." claims unchanged, Hamster's tiers unchanged (Free 10 briefs, Team $40 per creator per month, Enterprise $200), and npm read 62,912 downloads over the trailing month to 2026-11-22.
- 2026-12-02 - Resolved the preflight license finding (the LICENSE file read: the MIT text followed by the Commons Clause Condition v1.0 withholding the right to Sell, reported by GitHub as no SPDX assertion) and refreshed counts (2,643 forks, main's newest commit still 2026-04-23 with the 2026-12-02 push landing off main, 0.43.1 still the newest release, npm 60,126 downloads over the trailing month to 2026-12-02).
- 2026-12-09 - Rotation re-verification with every cited URL re-fetched live (repository, API, releases, LICENSE, both Hamster pages, docs, npm): all claims confirmed, the repo still quiet since April 2026 (main's newest commit 2026-04-23), 0.43.1 still the newest release, the Commons Clause license unchanged, Hamster's tiers unchanged (Free $0 with 10 briefs a month, one team, and one repository, Team $40 per creator per month or $400 a year, Enterprise $200), the product page's MIT-licensed claim unchanged, and npm read 61,026 downloads over the trailing month to 2026-12-08.
- 2026-12-12 - Rotation re-verification with every cited URL re-fetched live (repository, API, releases, LICENSE, both Hamster pages, docs, npm): all claims confirmed, the repo still quiet since April 2026 (main's newest commit 2026-04-23, pushed_at still reading 2026-12-02 off main), 0.43.1 still the newest release, the Commons Clause license unchanged, Hamster's tiers unchanged (Free $0, Team $40 per creator per month or $400 a year, Enterprise $200), the product page's "Open source. Always." and "Taskmaster is MIT licensed" claims unchanged, and npm eased to 55,184 downloads over the trailing month to 2026-12-11.
- 2026-12-16 - Resolved the dead Hamster product page (the /research/taskmaster path went 404 in Hamster's pivot of tryhamster.com to Hamster OSS; the "Open source. Always." MIT-licensed claim survives in the 2026-10-18 archive), recorded Hamster's instance pricing replacing the creator tiers (Micro $9/mo through Large $519/mo with usage add-ons), and refreshed counts (2,645 forks, pushed_at 2026-12-15 off main with main still at 2026-04-23, 0.43.1 still the newest release, npm 54,229 downloads over the trailing month to 2026-12-15).
- 2026-12-17 - Rotation re-verification with every cited URL re-fetched live (repository, API, releases, the LICENSE re-read with its MIT text and Commons Clause intact, the Hamster pricing page with its instance plans unchanged, the 2026-10-18 archive still carrying the Open-source-Always and MIT-licensed claims, docs, npm): all claims confirmed, the repo still quiet since April 2026 (main's newest commit 2026-04-23, pushed_at still 2026-12-15 off main), 0.43.1 still the newest release, and counts refreshed (2,647 forks, npm 54,661 downloads over the trailing month to 2026-12-16).
- 2026-12-20 - Rotation re-verification with every cited URL re-fetched live (repository, API, releases with 0.43.1 still the newest, the LICENSE re-read with its MIT text and Commons Clause intact, the Hamster pricing page with its instance plans unchanged from Micro $9 through Large $519 with the usage add-ons, the 2026-10-18 archive still carrying the Open-source-Always and MIT-licensed claims, docs, npm): all claims confirmed, the repo still quiet since April 2026 (main's newest commit 2026-04-23, pushed_at still 2026-12-15 off main), and counts refreshed (2,646 forks, npm 57,030 downloads over the trailing month to 2026-12-16).
- 2026-12-27 - Rotation re-verification with every cited URL re-fetched live (repository, API, releases with 0.43.1 still the newest, docs, the LICENSE, the Hamster pricing page, the archived Hamster research piece, npm): all claims confirmed, pushed_at still reading 2026-12-15 off main, and the npm figure refreshed (62,815 downloads over the trailing month to 2026-12-26).
- 2026-12-31 - Rotation re-verification with every cited URL re-fetched live (repository, API, releases, the LICENSE, Hamster pricing, the archived Hamster research piece, docs, npm): all claims confirmed, pushed_at still 2026-12-15 off main with main's newest commit still 2026-04-23, 0.43.1 still the newest release, and counts refreshed (2,647 forks, 65,315 npm downloads over the trailing month to 2026-12-27).

## See also

- [beads](../beads/index.md) - the MIT counterpoint with no vendor
- [Backlog.md](../backlog-md/index.md) - the review-gate counterpoint
- [GitHub Spec Kit](../../spec-driven-development/spec-kit/index.md) - the spec-first layer, still vendor-neutral
- [Continue](../../surfaces/continue/index.md) - the other 2026 open-source-to-commercial exit this section tracks

## References

- https://github.com/eyaltoledano/claude-task-master - README and the Hamster product links
- https://api.github.com/repos/eyaltoledano/claude-task-master - stars, forks, quiet push dates as of 2026-12-26
- https://github.com/eyaltoledano/claude-task-master/releases - v0.43.1, 2026-03-31, the last release, re-confirmed 2026-12-26
- https://github.com/eyaltoledano/claude-task-master/blob/main/LICENSE - the Task Master License read 2026-12-02: the MIT License text under a 2025 Eyal Toledano and Ralph Khreish copyright, then the Commons Clause License Condition v1.0 withholding the right to Sell the software, which GitHub reports as no SPDX assertion <!-- preflight-license: unknown -->
- https://tryhamster.com/pricing - Hamster OSS instance plans (Micro $9/mo to Large $519/mo with usage pricing) as of 2026-12-16; carried the creator tiers from 2026-09-18, re-verified unchanged 2026-10-07 and 2026-11-13
- https://web.archive.org/web/20261018083456/https://tryhamster.com/research/taskmaster - the archived Taskmaster product page (the live /research/taskmaster path went 404 by 2026-12-16), carrying the "Open source. Always." and "Taskmaster is MIT licensed" claims, fetched 2026-12-16
- https://docs.task-master.dev/ - the documentation, still live, re-fetched 2026-12-26
- https://api.npmjs.org/downloads/point/2026-11-27:2026-12-27/task-master-ai - 65,315 downloads over the trailing month to 2026-12-27 (read 62,815 to 2026-12-26 the run before)
