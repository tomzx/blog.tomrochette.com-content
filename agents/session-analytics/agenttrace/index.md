---
title: AgentTrace
created: 2026-09-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=deepseek-v4.1-flash, llm=glm-5.3-flash, llm=glm-5.4, session-analytics, cost-tracking, cli, tui, open-source]
readability: 3
audience_notes: >
  Engineers running several coding agents who want a local, terminal-first audit of session cost, latency, failures, and health.
  Assumes you know where harnesses store session logs and what token accounting is.
---

AgentTrace is an MIT-licensed local-first Rust TUI and CLI that reads the session logs your coding agents already wrote and reports their cost, tokens, latency, failures, and health.

**AgentTrace's bet is the narrow one this category keeps proving out: the useful telemetry is already on disk, and the product is a fast local query over it, with governance reports and CI gates bolted on top.**

## What it is

One Rust binary gives both interfaces: run `agenttrace` with no action to open the TUI, or pass flags such as `--overview`, `--audit`, `--recommend`, `--mcp-governance`, `--context-trends`, and `--delivery-evidence` for CLI and JSON output.
It parses about 13 named coding-agent formats (Claude Code, Codex CLI, Qwen Code, Cline, Aider, Cursor exports, Hermes Agent, OpenCode, OpenClaw, Pi, Oh My Pi, Kimi CLI, Copilot-style logs) plus generic JSON and JSONL traces; v0.10.1 removed Gemini CLI (discontinued upstream), and Antigravity sessions under `~/.gemini/antigravity-cli` are still read.
Install paths are Homebrew, npm, curl, and cargo; v0.10.0 dropped winget, added checksum-verified installers, and added an `agenttrace update` self-updater.
Everything runs locally: no hosted backend is required, and tool steps keep metadata and duration without storing prompt, response, result, or tool-argument bodies.
Reports render as JSON, Markdown, or self-contained HTML, and `--overview` can gate a CI job on session health, critical sessions, and tool-failure rate.
Made by an independent developer (luoyuctl) under MIT.

## Status

Young and active: 143 stars (the dated baseline), 10 forks, 1 open issue, created 2026-05-01, last pushed 2026-12-14, latest release v0.11.0 on 2026-12-13 after v0.10.1 on 2026-10-05 (v0.10.0 and v0.9.1 on 2026-10-04), as of 2026-12-17.
v0.11.0 (2026-12-13) shipped the three commits that sat unreleased since 2026-10-05 and 10-06 (the parser cache-count clamp, the install.ps1 AGENTTRACE_VERSION pinning fixes, and the ureq 3 dependency migration) and rebuilt the analytics core: per-event multi-model accounting with a per-model token and spend breakdown in `Metrics.model_usage` and the dominant model selected by highest spend, the provider preserved only when reported or prefixed and never guessed, machine-readable `pricing_match_status` beside `PricingCoverage.unpriced_models`, 1-hour cache-write pricing and a 2026 model catalog, a diagnostics, waste, security, and governance pass over the report engine, and a refactored Explorer TUI, with the session cache rebuilt at schema 28; npm still distributes 0.10.1 as of 2026-12-13.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=luoyuctl/agenttrace&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=luoyuctl/agenttrace&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=luoyuctl/agenttrace&type=date&legend=top-left" />
</picture>

It is effectively a one-person project: the v0.9.0 and v0.10.0 changelists credit every feature pull request to the owner, with the one outside contributor's commit merged in v0.9.0.
The community footprint is nearly empty: a Hacker News search for the author returns nothing, and I found no Reddit discussion.
v0.9.1 and v0.10.0 (both 2026-10-04) rebuilt the session cache (schema v24, so the first launch after upgrading re-parses history), fixed Claude Code transcripts being misclassified as Qwen Code, attributed Claude Code subagent cost and tokens to the parent session, added --daily/--weekly/--monthly reports with a --timezone flag and 5-hour --blocks, and shipped the self-updater.
v0.10.1 (2026-10-05) corrected token accounting across agents (Claude Code and Codex totals move down, WorkBuddy up), rebuilt the cache again at schema v26, and removed Gemini CLI support because Gemini CLI was discontinued upstream.
**A pre-1.0 single-maintainer tool with serious packaging but no independent verification, so read its roadmap and issue tracker rather than its README for what actually ships.**

## Strengths

- Breadth of local parsing is unusually wide for its age: about 13 named harness formats plus generic JSON and JSONL behind one binary.
- Slow-run diagnosis is the differentiator: it surfaces long gaps, hanging sessions, retry loops, slow tool calls, large parameters, and context pressure, which the cost-first tools in this category do not.
- Governance reports are deliberate about evidence quality, labeling cost and delivery numbers as estimates or heuristics and reporting parse and pricing confidence instead of hiding gaps, machine-readable since v0.11.0 (`pricing_match_status` and `PricingCoverage.unpriced_models`).
- CI integration is first class: `--overview` exits with code 2 on a failed health, critical-session, or tool-failure gate, and it can keep JSON on stdout while writing a Markdown or HTML artifact.
- Distribution punches above its size: Homebrew tap, npm, curl, and cargo (winget dropped in v0.10.0), with a documented parser contribution flow.

## Cautions

- Cost and delivery evidence is self-labeled as estimated: unknown models fall back to pricing, and the README says outright these are not provider billing or proof a commit reached main.
- Pre-1.0 with a fast-moving report schema, so scripts consuming the governance JSON should expect churn.
- One maintainer and no third-party benchmark or discussion, so reliability claims rest on the README, the CI workflow, and the maintainer's own tests.
- It reads logs, so coverage is only as complete as each harness writes, and unsupported formats degrade to `Limited` capability levels rather than a full trace.
- There is no live view and no line-level provenance: it answers what a run cost and why it was slow after the fact, not what an agent is doing now or which session wrote a line; the model and pricing provenance v0.11.0 reports is about which model answered an event and whether its price matched the catalog, not where a line of code came from.

## Pricing

Free and open source under MIT.
No paid tiers are published, and everything runs locally with no hosted service.

## Compared to

- [agentsview](../agentsview/index.md): the broader archive with 79 listed session sources and a web and desktop UI; AgentTrace is narrower but terminal-first and adds latency and anomaly diagnosis plus CI gates, so choose AgentTrace for slow-run triage and agentsview for cross-harness history at scale.
- [agents-observe](../agents-observe/index.md): the live hook-fed dashboard for Claude Code and Codex; AgentTrace is retrospective, so they answer different moments.
- [ctx](../ctx/index.md): the search-and-blame CLI; AgentTrace does not do provenance, and ctx does not do cost or latency, so a cost-conscious engineer may run both.

## Bottom line

**Recommended for terminal-first engineers running several harnesses who want a local audit of session cost, latency, and failures with CI gates, and who value a private, no-backend setup.**
Not for live observation, transcript search, or line-level provenance.

## Changes

- 2026-09-27 - Created.
- 2026-10-02 - Recorded the v0.9.0 release (an Oh My Pi parser fix from the project's first outside contributor, static CRT linking on Windows, and a Codex cost double-counting fix) and refreshed repository counts.
- 2026-10-05 - Recorded v0.9.1 and v0.10.0 (2026-10-04): the schema-v24 cache rebuild, the Qwen-misclassification fix, subagent cost attribution to parent sessions, timezone-aware period reports and 5-hour blocks, and the self-updater with winget dropped; refreshed repository counts.
- 2026-10-06 - Recorded v0.10.1 (2026-10-05): cross-agent token-accounting corrections (lower Claude Code and Codex totals), the schema-v26 cache rebuild, and Gemini CLI support removed as discontinued upstream, with Antigravity sessions still read; the format count and the matrix's agents-covered cell updated, repository counts refreshed, and the ROADMAP reference repointed to docs/ROADMAP.md after the file moved from the repository root.
- 2026-10-07 - Added the luoyuctl/agenttrace star history chart to the Status section.
- 2026-10-17 - Corrected the Strengths coverage line from about 15 to about 13 named formats, stale since v0.10.1 removed Gemini CLI; releases (still v0.10.1) and repository state re-verified unchanged since 2026-10-16.
- 2026-10-25 - Rotation re-verification: every cited URL re-fetched and live; no release after v0.10.1 with the three 2026-10-05/06 default-branch commits (a parser cache-count clamp, install pinning fixes, a ureq 3 migration) still unreleased, npm still at 0.10.1, the empty Hacker News footprint unchanged, and repository counts refreshed (forks 9 to 8).
- 2026-10-28 - Volatile re-verification: no release after v0.10.1 and no default-branch commit since 2026-10-06, the 2026-10-26 push landing on side branches; open issues refreshed 6 to 7.
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched and live; no release after v0.10.1, no default-branch commit since 2026-10-06 (the 2026-11-03 push landing on side branches per the pushed-at ruling), npm still 0.10.1, and the empty Hacker News footprint unchanged; open issues refreshed 7 to 6.
- 2026-11-15 - Rotation re-verification: every cited URL re-fetched and live; no release after v0.10.1, no default-branch commit since 2026-10-06, npm still 0.10.1, and the empty Hacker News footprint unchanged; forks refreshed 8 to 9 and open issues 6 to 5.
- 2026-11-18 - Volatile re-verification: no release after v0.10.1 and no default-branch commit since 2026-10-06, the 2026-11-16 push landing on side branches per the pushed-at ruling; forks and open issues unchanged at 9 and 5.
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched and live; no release after v0.10.1 and no default-branch commit since 2026-10-06, the 2026-11-23 and 11-30 pushes each a dependabot branch opened and deleted off main per the pushed-at ruling; npm still at 0.10.1, the Hacker News search still empty, and the README coverage list still thirteen named formats; corrected the Strengths install list, which still named winget after v0.10.0 dropped it; forks and open issues unchanged at 9 and 5.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched and live; no release after v0.10.1 and no default-branch commit since 2026-10-06, npm still at 0.10.1, and the empty Hacker News footprint unchanged; forks 9 to 10 and open issues unchanged at 5.
- 2026-12-13 - Recorded v0.11.0 (2026-12-13: the three commits unreleased since 2026-10-05 and 10-06 shipped, per-event multi-model accounting with a per-model token and spend breakdown and the provider preserved only when reported or prefixed, machine-readable `pricing_match_status` beside `PricingCoverage.unpriced_models`, 1-hour cache-write pricing with a 2026 model catalog, a diagnostics, waste, security, and governance pass, and a refactored Explorer TUI, session cache rebuilt at schema 28); the no-provenance Caution qualified as line-level only, the governance Strength gained the machine-readable pricing coverage, every cited URL re-fetched and live with the README coverage list still about 13 named formats, repository counts refreshed (open issues 5 to 4), and npm still at 0.10.1.
- 2026-12-14 - Volatile re-verification: no release after v0.11.0 and no default-branch commit after it, the 2026-12-14 push landing off the default branch; npm still distributes 0.10.1; open issues 4 to 3, forks unchanged at 10, the pushed date moved to 2026-12-14.
- 2026-12-17 - Rotation re-verification: every cited URL re-fetched and live; no release after v0.11.0 (read from the per_page=100 releases feed) and no default-branch commit after it, the pushed date unchanged at 2026-12-14; npm still distributes 0.10.1 with v0.11.0 unpublished there; the README coverage list still thirteen named formats beside generic JSON and JSONL traces; the empty Hacker News footprint unchanged; the Compared-to line's agentsview figure swept from more-than-60 formats to 75 supported-agent rows per the sibling-count ruling; open issues 3 to 1, forks unchanged at 10.
- 2026-12-22 - Volatile re-verification: no release after v0.11.0 (read from the per_page=100 releases feed) and no default-branch commit after it, the 2026-12-21 push landing off the default branch; npm still distributes 0.10.1 with v0.11.0 unpublished there (re-read); open issues unchanged at 1 through the issues-only search with the repos endpoint reading 3, the difference two open pull requests; forks unchanged at 10, the pushed date moved to 2026-12-21.
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com lines answered 403 to the unauthenticated batch and were read through the authenticated API per the transient-403 ruling); no release after v0.11.0 (read from the per_page=100 releases feed) and no default-branch commit after it, the pushed date unchanged at 2026-12-21; npm still distributes 0.10.1 with v0.11.0 unpublished there (re-read); open issues unchanged at 1 through the issues-only search with the repos endpoint reading 3 counting two open pull requests.
- 2026-12-28 - Volatile re-verification: no release after v0.11.0 (read from the per_page=100 releases feed) and no default-branch commit after it, the 2026-12-28 push landing off the default branch; npm still distributes 0.10.1 with v0.11.0 unpublished there; open issues unchanged at 1 through the issues-only search with the repos endpoint reading 3 counting two open pull requests, forks unchanged at 10, the pushed date moved to 2026-12-28.
- 2027-01-01 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com lines answered 403 to the unauthenticated batch and were read through the authenticated API per the transient-403 ruling); no release after v0.11.0 (read from the per_page=100 releases feed) and no default-branch commit after it, master's newest commit still 2026-12-13 so the README coverage list and governance claims stand on the 12-13 read, and the pushed date unchanged at 2026-12-28; npm still distributes 0.10.1 with v0.11.0 unpublished there (re-read); the empty Hacker News footprint unchanged; open issues unchanged at 1 through the issues-only search with the repos endpoint reading 3 counting two open pull requests, forks unchanged at 10; the Compared-to agentsview figure swept from 75 supported-agent rows to the current 79 listed session sources per the sibling-count ruling (owed by the 12-30 recount).

## See also

- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison this note joins
- [agentsview](../agentsview/index.md) - the wider local archive for cross-harness history and cost
- [agents-observe](../agents-observe/index.md) - the live dashboard that answers the question AgentTrace answers only after the run
- [ctx](../ctx/index.md) - the provenance sibling that maps code back to the session that wrote it

## References

- https://github.com/luoyuctl/agenttrace - the repository, MIT license, description, and topics (re-fetched 2026-12-13)
- https://raw.githubusercontent.com/luoyuctl/agenttrace/master/README.md - the coverage list, governance flags, install paths, privacy statements, and report formats (re-fetched 2026-12-13)
- https://raw.githubusercontent.com/luoyuctl/agenttrace/master/docs/guides/ci-integration.md - the CI gate flags, exit code 2, and report artifacts (re-fetched 2026-12-13)
- https://raw.githubusercontent.com/luoyuctl/agenttrace/master/docs/ROADMAP.md - the local-first scope and explicit non-goals (moved from the repository root) (re-fetched 2026-12-13)
- https://api.github.com/repos/luoyuctl/agenttrace - 143 stars (the dated baseline), 10 forks, open issues unchanged at 1 through the issues-only search with the repos endpoint reading 3, counts re-read 2026-12-22
- https://api.github.com/repos/luoyuctl/agenttrace/releases - the v0.11.0 release on 2026-12-13, the v0.9.0 release date, v0.9.1 and v0.10.0 on 2026-10-04, and v0.10.1 on 2026-10-05 (re-fetched 2026-12-13)
- https://registry.npmjs.org/@zack78/agenttrace - the npm package, latest 0.10.1, v0.11.0 not yet published there (re-verified 2026-12-14)
- https://hn.algolia.com/api/v1/search?query=luoyuctl - the empty Hacker News footprint behind the thin-community claim (re-fetched 2026-12-13)
