---
title: roborev
created: 2026-10-06
updated: 2026-12-08
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, code-review, ai-review, open-source, developer-tools]
readability: 3
audience_notes: >
  Engineers running coding agents who want review inside the loop, at commit time,
  on their own model subscriptions, and who can weigh a young tool whose quality
  evidence lives mostly in its famous author's channels.
---

roborev is an MIT-licensed background code review daemon from Kenn Software that reviews every commit with the coding agents you already run, keeps findings in a ledger until they are addressed, and now also reviews GitHub and GitLab pull requests with multi-agent panels.

## What it is

**It moves the review loop from the pull request to the commit, where agent-written code is still cheap to fix.**
A post-commit git hook (installed with `roborev init`) reviews each commit in the background using auto-detected local agents, with eleven named in the docs from Codex and Claude Code through Grok Build.
Findings land in a terminal or browser UI ledger, persist until they are addressed, and flow back into active agent sessions through the agent hook.
The PR layer arrived with 0.57: a daemon CI poller reviews open GitHub pull requests through subagent review panels with a synthesis parent review, and GitLab merge requests get the same treatment.
It is a Go binary from Kenn Software LLC, the company led by Wes McKinney (the creator of pandas), free under MIT with Homebrew, script, and `go install` installs.

## Status

**Active and unusually fast-moving, with adoption concentrated around its author's reputation.**
The repo (kenn-io/roborev) was created January 5, 2026 and shows 1,749 stars, 166 forks, and 54 contributors as of 2026-10-11, pushed the same day.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=kenn-io/roborev&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=kenn-io/roborev&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=kenn-io/roborev&type=date&legend=top-left" />
</picture>

The release train ran from v0.33 (2026-02-17) to v0.77.0 (2026-12-01), 126-plus releases in just over nine months.
The project moved twice: both wesm/roborev and roborev-dev/roborev now redirect to kenn-io/roborev, and Kenn's site pairs it with the sibling tools AgentsView and msgvault.
The HN record is thin, and I state that as a finding: a 4-point, zero-comment launch thread (46515428, January 2026) and two 1-point resubmits since, so the visible validation lives in the author's blog, a Posit profile, and podcast appearances rather than in independent discussion.
The first independent end-to-end eval to include it (Agent Skills Hub, October 10, 2026) reports roborev finding all eight planted defects across twelve small PRs with zero false alarms at 0.9 findings per PR in 13 minutes, reviewing with a gpt-6-astra model through OpenCode, though that eval's headline cuts the other way: bare Claude Code with no tool installed matched the 8-of-8 score, so roborev separates on noise and workflow, not on detection.
v0.72.0 (October 16, 2026) adds a rebuttal flow (`comment --rebuttal --finding` asks the original reviewer to reassess a finding as confirmed, refuted, or superseded), planning before fixes (`fix --plan`, `refine --plan`, with a plan-only mode), a goal review type for specifications, linked plans, and open Kata tasks (with a `roborev-superpowers` skill and an optional artifact watcher), and remote review history over HTTPS with repository-scoped signing keys.
v0.73.0 (October 23, 2026) adds an opt-in `test-value` review type that recommends removing tests protecting no behavior the repository owns (medium severity by default, never asks for more tests, and the custom `test-value` type name is now reserved), Muse Code agent support (1.4.10 or later, `muse` on PATH or `muse_cmd`, pay-as-you-go via model muse-spark-1.3), and separate index-text and search-query prefix overrides.
v0.74.0 (October 27, 2026) hardens the judge and widens what can be judged: a `/roborev-setup-review` skill configures a custom review by conversation (the agent proposes review types, rubrics, and a panel, writing nothing until approved), strict review tool policies lock a review to read-only tools plus the exact MCP tools it names, strict Claude Code reviews run in a fresh locked-down session that loads only Read, Glob, Grep, and the granted tools and ignores user and project settings, `binary_evidence` shows reviewers committed PDFs and images, and document review panels review documents as well as code, labeling findings by rubric.
v0.75.0 (November 9, 2026) adds intent checking (reviews now test whether a change does what its commit messages and pull-request description say it should), findings that carry a kind, topic, confidence, and file-and-line location, ranked by severity, panel agreement, and confidence (exported reviews move to schema version 3, so export clients built for version 2 or lower need regenerating), an opt-in `--type exhaustive` review that reports every supported problem including small concrete ones (about 50 percent more issues at the same accuracy in the vendor's tests, slower and costlier), `synthesis_instructions` for panels (the synthesis agent can read the repository with read-only tools to check findings against the code), and a CI-poller pre-check that tests each synthesized finding in a sandboxed copy of the pull request and posts only the ones that hold up (`[ci] check = true`).
v0.76.0 (GitHub release published November 25, 2026, one day after the 2026-11-24 fetch found it cut in the changelog only): the CI poller can review each new first-parent commit on the default branch, scheduled analysis keeps findings for tracked files current, review panels run through the daemon API, the CI checker's kept and dropped findings are readable in the review document, and `roborev agent setup` connects agent hooks and skills in one command.
Its upgrade notes are the caution: five SQLite migrations (schema versions 15 through 19) that releases 0.72.0 through 0.75.x refuse to open, a PostgreSQL mirror schema move from 24 to 25, a nothing-to-review review ending as `skipped` with no verdict instead of passing, and CI reviews skipping the hooks, MCP servers, and plugins a pull request adds to the reviewed checkout.
v0.77.0 (GitHub release published December 1, 2026) ships the entry that sat Unreleased on 2026-11-29: synthesized pull request comments fold findings marked nit or unlikely behind expandable folds while High, Critical, and security findings stay inline, `job show` and the TUI fold them into a hidden count (`--all` in the CLI, `e` in the TUI), the TUI shows when a review was queued, when it finished, and how long it took, custom review types run on Gemini through `agy` with schema output (`agy` 1.1.8 or later), the export format pins with the optional `schema_version` parameter (default 2), and retained Codex runs record the project label assigned when they started, and prebuilt wheels for macOS, Linux, and Windows now publish on PyPI (`uv tool install roborev` or `pip install roborev`; version 0.77.0, uploaded December 1, 2026).
An Unreleased entry is back at the head of the changelog, carrying so far only an upgrade note: under `--server`, `repo show` needs a daemon from this release or later, and `repo list` needs one when repositories are present.
Main has merged past it since December 2 without listing the work yet, among the fixes timed-out reviews moving to the backup agent (#1915), review waits kept alive through daemon outages (#1916), one stalled git fetch no longer halting CI polling (#1888), and stale export cursors exiting 3 so collectors can recover (#1914), plus repository management in the Settings page (#1903) and benchmarks and production-scale fixtures flagged in review prompts (#1926); main's latest commit lands December 5 (#1921, a sync fix saying when sync now leaves work behind, after December 4's #1924 matching teammates' reviews to SSH and HTTPS checkouts).
The Unreleased entry has since grown beyond that upgrade note, as read on 2026-12-08: review with omp (oh-my-pi, a fork of Pi) through `--agent omp`, limited to omp's read, grep, and glob tools, needing omp 19.2.0 or later, unable to review untrusted checkouts, and resuming sessions for branch session reuse, `roborev fix`, and rebuttals; an optional Kata swarm (`/roborev-kata-swarm`) that confirms or refutes review findings with independent evidence; a systemd user service that stops a manually started daemon sharing its data directory once the running reviews finish; and Agent Hook reminders that share one triage diagram across Stop, commit, failed-review, and injected reminders.
Main's latest commit is now December 8 (#1957, a kenn-io dependency update), after December 6 to 7 merged an omp review agent (#1863), a `--synthesis-model` flag on `ci review` (#1919), panel member stats and measured insights (#1948), a resizable split-screen queue pane in the TUI (#1912), a setup walk-through on an empty Reviews page (#1942), and more Kata work (explicit API connection settings #1422, existing workflows connected through Kata's API #1423, rubric archiving #1783 and #1784); v0.77.0 is still the latest published release (126 releases by the API's second page) and PyPI's newest upload.

## Strengths

- **Commit-time review with a persistent ledger is accountability infrastructure, not a notification stream: findings stay open until addressed, and `roborev compact` consolidates them.**
- Harness-agnostic by construction: it reviews with the agents you already pay for, so there is no vendor judge and no token markup.
- The PR panels synthesize multiple reviewer agents into one response and can include discussion from trusted collaborators as context.
- Team surfaces are present and growing: PostgreSQL sync for multi-machine history, an ACP adapter layer, GitHub App auth, and a gh-action workflow generator.

## Cautions

- **The independent quality record is thin and partly negative: a user reported it hallucinating findings (flagging changes that do not exist) too often for job use, and the changelog itself records false-positive fixes in 0.33 and later.**
- Coverage concentrates in the author's own channels (his engineering blog, Posit's flattering profile, podcast appearances), which is evidence of reach, not of review quality.
- Reviews bill to your own agents' tokens on every commit, so high-frequency committers carry a genuine cost with no included quota.
- Kenn Software's plan for monetizing a free MIT tool is undeclared: no pricing page and no funding announcement found as of 2026-10-06.

## Pricing

Does not apply: roborev is free and open source under MIT, run locally against your own agent subscriptions, with no paid tier found as of 2026-10-06.

## Compared to

- [CodeRabbit](../coderabbit/index.md): the hosted incumbent judges your code from a vendor cloud with learned rules and an exploit history; roborev keeps review local, on your agents, at commit granularity.
- [OpenCodeReview](../open-code-review/index.md): the other license-zero self-hosted path; `ocr` is a deterministic pipeline plus one agent over PRs and diffs, roborev is a resident daemon loop over commits with panels on PRs.
- [Greptile](../greptile/index.md): hosted whole-repo graph review; choose Greptile for zero-operations depth, roborev when review must sit inside the agentic loop itself.

## Bottom line

**Recommended for developers running coding agents at high commit volume who want findings captured while context is fresh, on their own models, without a vendor holding write access to their repositories.**
Not for teams that need an independently validated reviewer today, or a zero-maintenance hosted bot.
My disagreeable take: the PR is a legacy interface for agent-written code, and commit-ledger review is where the category should have gone when agents became the main authors; whether roborev wins that argument depends on whether the hallucination reports age out.

## Changes

- 2026-10-06 - Created after the entrant scan resolved the owner's 2026-09-20 star of kenn-io/roborev, which no earlier run had resolved; twelve sources fetched this run, including the critical LinkedIn hallucination report.
- 2026-10-07 - Added the kenn-io/roborev star history chart to the Status section.
- 2026-10-10 - Corrected the contributor count from 30 to 54; the earlier figure was the GitHub API's default 30-per-page cap, not the full paginated total.
- 2026-10-17 - Recorded v0.72.0 (October 16): the reviewer rebuttal flow with confirmed, refuted, or superseded verdicts, fix planning with `--plan`, goal review for specs, plans, and Kata tasks (plus the roborev-superpowers skill), and remote review history over HTTPS with signing keys.
- 2026-10-18 - Recorded the first independent end-to-end eval result (Agent Skills Hub, October 10): all eight planted defects found with zero false alarms at 0.9 findings per PR, matching the bare-agent control on detection while beating it on noise; nothing else changed.
- 2026-10-24 - Volatile re-verification: recorded v0.73.0 (October 23), the opt-in test-value review type that recommends removing tests protecting no owned behavior, Muse Code agent support, and separate index and query prefix overrides, with the release train at 122-plus releases.
- 2026-10-26 - Volatile re-verification: the push moved to October 26 with v0.73.0 still the latest release; nothing else changed.
- 2026-10-27 - Volatile re-verification: recorded v0.74.0 (October 27), the /roborev-setup-review conversational setup skill, strict review tool policies with MCP grants, strict locked-down Claude Code review sessions that ignore user and project settings, binary evidence for committed PDFs and images, and document review panels, taking the release train to 123-plus releases.
- 2026-10-30 - Volatile re-verification: the push moved to October 30 with v0.74.0 still the latest release; nothing else changed.
- 2026-11-01 - Volatile re-verification: the push moved to November 1 with v0.74.0 still the latest release; nothing else changed.
- 2026-11-05 - Volatile re-verification: the push moved to November 5 with v0.74.0 still the latest release; nothing else changed.
- 2026-11-07 - Volatile re-verification: the push moved to November 7 with v0.74.0 still the latest release; nothing else changed.
- 2026-11-11 - Volatile re-verification: recorded v0.75.0 (November 9), intent checking against commit messages and PR descriptions, findings carrying kind, topic, confidence, and location with severity, panel-agreement, and confidence ranking (export schema version 3, a regeneration requirement for older export clients), the opt-in exhaustive review type, synthesis instructions with read-only repo access, and the sandboxed CI finding pre-check, taking the release train to 124-plus releases; the push moved to November 11 with main active the same day.
- 2026-11-13 - Volatile re-verification: the push moved to November 13 with main active the same day (a refine-skill fix); v0.75.0 still the latest release.
- 2026-11-14 - Volatile re-verification: the push moved to November 14 with main active the same day (agent and web test stabilizations); v0.75.0 still the latest release.
- 2026-11-15 - Volatile re-verification: the push moved to November 15 with main's latest commit November 14; v0.75.0 still the latest release.
- 2026-11-18 - Volatile re-verification: the push moved to November 18 with main's latest commit November 17 (review-corpus screenshot capture in the docs); v0.75.0 still the latest release.
- 2026-11-20 - Volatile re-verification: the push and main's latest commit both moved to November 20 (a daemon-test stabilization); v0.75.0 still the latest release.
- 2026-11-22 - Volatile re-verification: the push and main's latest commit both moved to November 22 (a dependency bump); v0.75.0 still the latest release.
- 2026-11-24 - Volatile re-verification: recorded 0.76.0 as cut in the changelog on main (dated November 22, no published GitHub release yet: default-branch commit reviews from the CI poller, scheduled analysis, panels through the daemon API, the CI checker's results in the review document, one-command agent setup, with upgrade notes on five SQLite migrations older releases refuse, the skipped verdict for empty reviews, and CI reviews skipping pull-request-added agent configuration); the push and main's latest commit both moved to November 23; v0.75.0 still the latest published release.
- 2026-11-26 - Rotation re-verification plus volatile re-check: v0.76.0 published as a GitHub release on November 25, 2026 (the 2026-11-24 record had it cut in the changelog only), taking the train to 125-plus releases; main's latest commit moved to November 26 (#1862, a roborev entrypoint marker for Claude runs) with an Unreleased changelog entry (scheduled analysis defaulting to 20 files per run); every cited URL re-fetched live, the live docs changelog still listing 0.74.0 as its newest entry; prices and eval figures unchanged.
- 2026-11-29 - Volatile re-verification: v0.76.0 still the latest published release; the Unreleased changelog entry grew to fold low-severity and unlikely findings in `review --wait`, `job wait`, `job show`, and the TUI (`--all` or `e` to show them, `--from-skill` invocations keeping every finding) beside the scheduled-analysis default; main's latest commit moved to November 28 (#1868, deprecated search.embeddings.api_key_env handling) and pushed_at to November 29 on side branches; prices and eval figures unchanged.
- 2026-12-02 - Volatile re-verification: recorded v0.77.0 (published December 1: synthesized PR comments folding nit and unlikely findings behind expandable folds, the same fold in `job show` and the TUI, queue and finish timing in the TUI, custom review types on Gemini through `agy`, the `schema_version` export pin, and project labels on retained Codex runs), taking the train to 126-plus releases with no newer Unreleased entry on main; the push and main's latest commit both moved to December 2 (#1892, a kenn-io dependency update).
- 2026-12-04 - Volatile re-verification: v0.77.0 still the latest published release (126 releases by the API's last page), now with prebuilt wheels on PyPI; an Unreleased changelog entry is back with only a `--server` daemon upgrade note while main has merged unlisted work since December 2 (timed-out reviews moved to the backup agent, review waits kept alive through daemon outages, repository management in the Settings page, benchmark flagging in review prompts); the push and main's latest commit both moved to December 4 (#1924).
- 2026-12-05 - Volatile re-verification: v0.77.0 still the latest published release (126 releases by the API's last page); main's latest commit December 5 (the #1921 sync fix).
- 2026-12-05 - Added OpenSwarm to See also, the pull request gate whose verdict is an exit code against roborev's per-commit background daemon; every cited URL answered 200 on the re-fetch, v0.77.0 still the latest release and main's newest commit still #1921.
- 2026-12-08 - Rotation re-verification plus volatile re-check: v0.77.0 still the latest published release (126 releases) and PyPI's newest upload; the Unreleased changelog entry now lists the omp review agent, the Kata swarm, the systemd daemon takeover, and the shared Agent Hook triage diagram, recorded in Status with the December 6 to 8 merges (#1863, #1919, #1948, #1912, #1942, and the Kata work) and main's latest commit #1957; every cited URL answered 200.

## See also

- [CodeRabbit](../coderabbit/index.md) - the hosted incumbent whose vendor-cloud trade roborev refuses
- [OpenCodeReview](../open-code-review/index.md) - the other self-hosted, bring-your-own-agent reviewer
- [Greptile](../greptile/index.md) - hosted whole-repo context as the opposite answer to the same problem
- [OpenSwarm](../openswarm/index.md) - the pull request gate that fixes and re-reviews before it blocks, keeping its verdict in an exit code, where roborev reviews every commit in the background and keeps findings in a ledger
- [Code Review Feature Matrix](../code-review-feature-matrix/index.md) - where roborev now sits in the category
- [Code Review Without Reading the Code](../../../code-review-without-reading-the-code/index.md) - the corpus case for machine-scale review

## References

- https://github.com/kenn-io/roborev - repo facts: 1,749 stars, 166 forks, 54 contributors, MIT, created 2026-01-05 (GitHub API, as of 2026-10-11; re-queried 2026-10-17, 2026-10-20, 2026-10-22, 2026-10-24, 2026-10-25, 2026-10-26, 2026-10-27, 2026-10-30, 2026-11-01, 2026-11-05, 2026-11-07, 2026-11-11, 2026-11-13, 2026-11-14, 2026-11-15, 2026-11-18, 2026-11-20, 2026-11-22, and 2026-11-24, pushed 2026-11-23 with main's latest commit November 23 (a test-environment fix stopping agentsview servers started by isolated tests) and v0.75.0 the latest published release); re-queried 2026-11-26, pushed November 26 with main's latest commit November 26 (#1862, a roborev entrypoint marker for Claude runs) and v0.76.0 the latest published release; re-queried 2026-11-29, pushed November 29 on side branches with main's latest commit November 28 (#1868) and v0.76.0 still the latest published release; re-queried 2026-12-02, pushed December 2 with main's latest commit December 2 (#1892) and v0.77.0 the latest published release; re-queried 2026-12-04, pushed December 4 with main's latest commit December 4 (#1924) and v0.77.0 still the latest published release; re-queried 2026-12-05, pushed December 5 with main's latest commit December 5 (#1921) and v0.77.0 still the latest published release)
- https://raw.githubusercontent.com/kenn-io/roborev/HEAD/README.md - the two automation layers, the refine skill, and install paths
- https://roborev.io/docs/ - the ledger model, the agent hook, panels, PostgreSQL sync, and the ACP surface
- https://roborev.io/docs/agents.md - the eleven supported agents and the auto-detection fallback order
- https://roborev.io/docs/integrations/github.md - the CI poller, subagent panels with synthesis (0.57+), and trusted-collaborator context
- https://roborev.io/docs/changelog/ - the release train, the 0.33 false-positive work, and the gh-action generator; on 2026-11-24 the live page still listed 0.74.0 as its newest entry (the 0.75.0 entry was written after that tag), so the 0.76.0 record is grounded in the changelog source on main, the next reference; on 2026-11-26 the live page still listed 0.74.0
- https://github.com/kenn-io/roborev/releases - v0.76.0 (2026-11-25) latest: default-branch commit reviews from the CI poller, scheduled analysis, review hooks filtered by job source, and kept sandboxed Codex checker logs; before it v0.75.0 (2026-11-09): intent checking against commit messages and PR descriptions, finding kinds, topics, and confidence with ranked output (export schema v3), the opt-in exhaustive review type, synthesis_instructions with read-only repo access, and the CI poller's sandboxed finding pre-check; the release list spans 13 pages, so 124-plus releases (GitHub API and releases page, v0.72.0 and list as of 2026-10-17, v0.73.0 fetched 2026-10-24, v0.74.0 fetched 2026-10-27, v0.75.0 fetched 2026-11-11, v0.75.0 re-confirmed latest 2026-11-24, v0.76.0 fetched 2026-11-26, v0.77.0 fetched 2026-12-02 and re-confirmed latest 2026-12-04, the list at 126 releases by the API's last page)
- https://raw.githubusercontent.com/kenn-io/roborev/main/docs/changelog.md - the changelog source on main: the 0.76.0 entry dated 2026-11-22 with its upgrade notes, new features, improvements, and fixes, ahead of its GitHub release, fetched 2026-11-24, re-fetched 2026-11-26 (now headed by an Unreleased entry, the 0.76.0 release published November 25), re-fetched 2026-11-29 (the Unreleased entry now also folding low-severity and unlikely findings in local reviews, PR comments, and the TUI); re-fetched 2026-12-02 (the 0.77.0 entry dated 2026-12-01 at the head of the file, no Unreleased entry above it); re-fetched 2026-12-04 (an Unreleased entry back above 0.77.0, carrying only the `--server` daemon upgrade note, beside the 0.77.0 entry's PyPI wheels line)
- https://pypi.org/pypi/roborev/json - prebuilt release wheels on PyPI, version 0.77.0 uploaded December 1, 2026 and the only release listed (fetched 2026-12-04)
- https://raw.githubusercontent.com/kenn-io/roborev/v0.75.0/docs/changelog.md - the changelog as tagged for v0.75.0: its newest entry is 0.74.0, the 0.75.0 entry having been written after the tag, fetched 2026-11-24
- https://hn.algolia.com/api/v1/items/46515428 - the 4-point, zero-comment launch thread, the thin-footprint signal
- https://wesmckinney.com/blog/agentic-engineering-aug-2026/ - the author's workflow grounding the design, roborev as the verification layer beside Superpowers
- https://posit.co/blog/the-prolific-output-of-wes-mckinney-in-the-age-of-agentic-engineering/ - the independent profile of author and tool, and the source linking the pre-transfer roborev-dev org
- https://kenn.io/ - Kenn Software LLC, the author, and the sibling AgentsView and msgvault projects
- https://www.linkedin.com/posts/semyon-a-sinchenko_why-i-still-use-aider-in-2026-code-ownership-activity-7437170160362340352--SNB - the critical user report of hallucinated findings
- https://raw.githubusercontent.com/zhuyansen/agent-skills-hub/main/ops/review-runs/RESULTS.md - the independent end-to-end eval (October 10, 2026): roborev 8 of 8 planted defects, zero false alarms, 0.9 findings per PR, 13 minutes, gpt-6-astra reviewer, fetched 2026-10-18
