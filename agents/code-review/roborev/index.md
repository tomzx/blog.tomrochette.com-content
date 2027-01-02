---
title: roborev
created: 2026-10-06
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, llm=deepseek-v4.1-flash, code-review, ai-review, open-source, developer-tools]
readability: 3
audience_notes: >
  Engineers running coding agents who want review inside the loop, at commit time,
  on their own model subscriptions, and who can weigh a young tool whose quality
  evidence lives mostly in its famous author's channels.
---

roborev is an MIT-licensed background code review daemon from Kenn Software that reviews every commit with the coding agents you already run, keeps findings in a ledger until they are addressed, and now also reviews GitHub and GitLab pull requests with multi-agent panels.

## What it is

**It moves the review loop from the pull request to the commit, where agent-written code is still cheap to fix.**
A post-commit git hook reviews each commit in the background using the coding agents you already run, auto-detected, and findings persist in a terminal or browser ledger until they are addressed, flowing back into active agent sessions.
A CI poller also reviews open GitHub and GitLab pull requests through multi-agent panels with a synthesis review.
It is a free MIT Go binary from Kenn Software LLC, the company led by Wes McKinney, the creator of pandas.

## Status

**Active.**
Pushed 2027-01-01, with main's latest commit the #2933 and #2940 dependency-update merges (GitHub API, as of 2027-01-01).
Merges continue, the latest the #2940 dependency-update merge of 2027-01-01.
Latest release: v0.80.0, published 2026-12-23.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=kenn-io/roborev&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=kenn-io/roborev&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=kenn-io/roborev&type=date&legend=top-left" />
</picture>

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
- 2026-12-09 - Recorded v0.78.0 (published December 8): the formerly Unreleased work shipped (the omp review agent, the Kata swarm, the systemd takeover, the Agent Hook triage diagram) beside the Kata server integration with doctor checks, rubric digest display and archiving onto Kata issues, one-decision `roborev compact`, linked agent-session excerpts on commit reviews, experiment reports, the run-level synthesis model flag, the resizable TUI pane, backup-agent takeover on the first timeout, and the `roborev.skills` to `roborev_skills` MCP rename, taking the train to 127 releases with PyPI's newest upload 0.78.0; the changelog on main groups by minor release and still heads with the Unreleased upgrade notes; main's latest commit December 9 (#1939); completed the non-volatile page re-read owed from the 2026-12-08 gap (README, docs, agents page, GitHub integration, blog, profile, and eval sources re-read, facts standing) and corrected the supported-agent count from eleven to twelve (Muse Code listed since October), the docs agents URL reading through its www redirect.
- 2026-12-10 - Volatile re-verification: v0.78.0 still the latest published release; the push and main's latest commit both moved to December 10 (#1989, a kit-ui dependency digest update), with main's December 9 merges adding repository review flows and Kata reply lookup to the agent hook (#1977) and moving the daemon to run from its data directory (#1976).
- 2026-12-11 - Rotation re-verification plus volatile re-check: v0.78.0 still the latest published release (127 releases, PyPI's newest upload unchanged); the changelog on main now carries the 0.78.0 heading above 0.77.0 with a new Unreleased entry above it (the Linux systemd daemon-restart fix), both recorded in Status; main's latest commit moved to December 11 (#2004, the Go 1.27.5 toolchain bump) with the December 10 to 11 merges listed in Status; every cited URL re-fetched live.
- 2026-12-12 - Volatile re-verification: v0.78.0 still the latest published release (the changelog's Unreleased entry unchanged on the re-fetch); main's latest commit moved to December 12 (#2017, approving new Codex hooks during consented setup), with the December 11 to 12 merges listed in Status (review agents found after roborev starts, kit and kenn-io dependency updates).
- 2026-12-13 - Volatile re-verification: v0.78.0 still the latest published release; the Unreleased changelog entry carries the same Linux systemd daemon-restart fix, its wording now naming the stop-before-shutdown fallback for units it cannot restart safely; main's latest commit moved to December 13 (the #2016 agent-hook fix acting on the first failed review when a repository asks), with the December 12 to 13 merges listed in Status.
- 2026-12-14 - Volatile re-verification: main's latest commit moved to December 14 (the #2046 kenn-io dependencies update to v0.67.0, after the kit digest updates and the #2041 signed-out Codex detection fix) with pushed_at December 14, the merges listed in Status; v0.78.0 still the latest published release, and the changelog's Unreleased entry grew a second bug fix (browser Reviews-page setup errors staying in view with a Retry offer).
- 2026-12-15 - Volatile re-verification: recorded v0.79.0 (published December 14): the `[tui] layout` setting, omp as a full agent platform (hook, skills, and MCP install with profile-variable directory selection, custom review types, rebuttals, and classification at omp 19.5.1 or later), `[agent_hook] act_on_first_failed_review`, the `review_flow` DOT graph, consented Codex hook approval in background setup, hardened secret-file permissions, and `daemon_managed = true`, with SQLite migration 27 unopenable by 0.72.0 through 0.78.x; both Unreleased fixes shipped with it and the changelog on main now heads with the 0.79.0 entry; PyPI's newest upload 0.79.0; the push and main's latest commit moved to December 15 (the #2088 web review-agent-setup link fix).
- 2026-12-16 - Volatile re-verification: the push and main's latest commit moved to December 16 (the #2102 kit digest update, after #2100's kit digest update and #2098's kenn-io dependency updates), with pushed_at December 16; v0.79.0 still the latest published release, and the changelog on main still heads with the 0.79.0 entry with no Unreleased entry above it.
- 2026-12-17 - Rotation re-verification plus volatile re-check: v0.79.0 still the latest published release, PyPI's newest upload unchanged, and the live docs changelog now listing through 0.79.0 (it stopped at 0.77.0 through the 2026-12-09 read); the changelog on main still heads with the 0.79.0 entry with no Unreleased entry above it; main's latest commit and pushed_at moved to December 17 (the #2128 kit-ui digest update, after #2081 offering the other installed agent when the review agent isn't signed in); every cited URL re-fetched live, the two GitHub-API URLs 403-throttled in the batch and re-fetched through the authenticated API, with the twelve-agent docs list, the Agent Skills Hub eval row (roborev 8 of 8, zero false alarms, 0.9 findings per PR, 13 minutes, gpt-6-astra), and the 4-point launch thread all standing.
- 2026-12-18 - Rotation re-verification plus volatile re-check: v0.79.0 still the latest published release, PyPI's newest upload unchanged, and the changelog on main still heading with the 0.79.0 entry with no Unreleased entry above it; main's latest commit and pushed_at moved to December 18 (the #2143 kit-ui dependency digest update); the README, the docs surfaces (the ledger model, ACP, PostgreSQL sync, the CI poller, subagent panels, trusted collaborators), the twelve-agent docs page, and the Agent Skills Hub eval row re-read standing; every cited URL re-fetched live.
- 2026-12-19 - Volatile re-verification: main's latest commit and pushed_at moved to December 19 (#2148, web-side repository filtering and per-origin automatic review management); v0.79.0 still the latest published release, and the changelog on main still heads with the 0.79.0 entry with no Unreleased entry above it.
- 2026-12-22 - Volatile re-verification: main's latest commit and pushed_at moved to December 22 (the #2226 job show --json parseability fix, with the December 20 to 22 merges listed in Status); v0.79.0 still the latest published release, and the changelog on main still heads with the 0.79.0 entry with no Unreleased entry above it.
- 2026-12-23 - Volatile re-verification: main's latest commit and pushed_at moved to December 23 (#2284, another kenn-io dependencies update); v0.79.0 still the latest published release, and an Unreleased changelog entry is back above the 0.79.0 heading, carrying the ROBOREV_AUTH_KEY authentication upgrade note and a bundled-skills upgrade note.
- 2026-12-25 - Volatile re-verification: recorded v0.80.0 (GitHub release published December 23, the train at 129 releases): CI findings a labeling run calls minor or unlikely folding behind label = true (with label_model and label_reasoning; high, critical, and security findings never fold, and installations reading labeled reviews must upgrade first), the Pi agent hook, skills, and MCP entry, fix --goal, fix --resume-session, agent hook check and uninstall, and a Settings model picker; the docs changelog on main still heads with the Unreleased section above the 0.79.0 entry with no 0.80.0 heading cut, so the release notes live on the GitHub release alone; main's latest commit and pushed_at moved to December 25 (the #2831 blank-options refusal, after #2855's and #2856's dependency updates).
- 2026-12-26 - Volatile re-verification: main's latest commit and pushed_at moved to December 26 (the #2868 kit digest update, after #2866's kit digest update and #2862's CLI performance fix showing finished task and analysis results within a second); v0.80.0 still the latest published release.
- 2026-12-27 - Volatile re-verification: main's latest commit and pushed_at moved to December 27 (the #2880 update of go.kenn.io/kit to v0.73.1, after #2879's CI fix reporting skipped pull requests when the GitHub App lacks Checks permission); v0.80.0 still the latest published release.
- 2026-12-28 - Volatile re-verification: main's latest commit and pushed_at moved to December 28 (the #2794 CLI refactor giving each group of commands its own package); v0.80.0 still the latest published release, and the Unreleased changelog entry stands unchanged above the 0.79.0 heading.
- 2026-12-29 - Volatile re-verification: the push and main's latest commit moved to December 29 (main's latest the December 28 #2613 merge moving the release image to distroless Debian, a breaking build change, beside #2890's MCP discovery for non-voting panel reviews); v0.80.0 still the latest release; the Unreleased changelog entry carries the distroless-image upgrade note.
- 2026-12-30 - Volatile re-verification: the push and main's latest commit moved to December 30 (the #2907 update of the kenn-io/kit action to v0.77.0); v0.80.0 still the latest release.
- 2027-01-01 - Volatile re-verification: the push and main's latest commit moved to January 1 (dependency-update merges #2933 and #2940); v0.80.0 still the latest release.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the install command, the install-path list, the agent-name detail, and the version-arrival marker; the facts and the references that still ground claims are unchanged.

## See also

- [CodeRabbit](../coderabbit/index.md) - the hosted incumbent whose vendor-cloud trade roborev refuses
- [OpenCodeReview](../open-code-review/index.md) - the other self-hosted, bring-your-own-agent reviewer
- [Greptile](../greptile/index.md) - hosted whole-repo context as the opposite answer to the same problem
- [OpenSwarm](../openswarm/index.md) - the pull request gate that fixes and re-reviews before it blocks, keeping its verdict in an exit code, where roborev reviews every commit in the background and keeps findings in a ledger
- [Code Review Feature Matrix](../code-review-feature-matrix/index.md) - where roborev now sits in the category
- [Code Review Without Reading the Code](../../../code-review-without-reading-the-code/index.md) - the corpus case for machine-scale review

## References

- https://github.com/kenn-io/roborev - repo facts: MIT, created 2026-01-05, pushed 2026-12-31 with main's latest commit the #2928 merge, v0.80.0 the latest release (GitHub API, as of 2026-12-31)
- https://raw.githubusercontent.com/kenn-io/roborev/HEAD/README.md - the two automation layers, the refine skill, and install paths
- https://roborev.io/docs/ - the ledger model, the agent hook, panels, PostgreSQL sync, and the ACP surface
- https://roborev.io/docs/agents.md - the twelve supported agents (Codex, Claude Code, Gemini, Copilot, Cursor, OpenCode, Droid, Kilo, Kiro, Pi, Grok Build, and Muse Code) and the auto-detection fallback order
- https://roborev.io/docs/integrations/github.md - the CI poller, subagent panels with synthesis (0.57+), and trusted-collaborator context
- https://roborev.io/docs/changelog/ - the changelog recording the 0.33 false-positive fixes, grounding the Cautions quality-record line
- https://github.com/kenn-io/roborev/releases - the releases page grounding the release ledger and the latest-release fact
- https://hn.algolia.com/api/v1/items/46515428 - the 4-point, zero-comment launch thread, grounding the Cautions thin-validation line
- https://wesmckinney.com/blog/agentic-engineering-aug-2026/ - the author's workflow grounding the design, roborev as the verification layer beside Superpowers
- https://posit.co/blog/the-prolific-output-of-wes-mckinney-in-the-age-of-agentic-engineering/ - the independent profile of author and tool
- https://kenn.io/ - Kenn Software LLC, the company behind roborev
- https://www.linkedin.com/posts/semyon-a-sinchenko_why-i-still-use-aider-in-2026-code-ownership-activity-7437170160362340352--SNB - the critical user report of hallucinated findings
