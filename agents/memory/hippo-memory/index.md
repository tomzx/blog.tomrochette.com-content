---
title: Hippo Memory
created: 2026-11-25
updated: 2026-12-18
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, memory, agent-memory, coding-agents, mcp, local-first, open-source]
readability: 3
audience_notes: >
  Engineers who correct the same coding agent in every session and want one store that every agent on the machine reads, profiled against the capture plugins and the transcript indexes.
  Assumes you know what Claude Code hooks, MCP, and BM25 retrieval are.
---

Hippo Memory (the hippo-memory npm package) is an MIT-licensed Node CLI and MCP server with zero runtime dependencies that stores the rules and lessons you teach one coding agent in a per-project SQLite store with markdown mirrors, weakens the memories behind bad answers, and serves the same store to every agent you run.

**Hippo's bet is that memory needs no model on its default path: capture finds rules and errors by word patterns, recall is BM25 with no network call, and every model-driven part is optional.**

## What it is

`hippo init` creates a `.hippo/` store in the project, adds a short block to an existing `CLAUDE.md` or `AGENTS.md`, installs Claude Code's hooks, and schedules a daily run at 6:15 that stores lessons from the day's commits and installs a local embedder (each part skippable with a flag).
`hippo recall` is keyword search with no model or network call, and `--why` shows the match.
A `SessionEnd` hook pins what you said as always, never, or must; `hippo outcome --bad` weakens the memories behind a bad answer; `hippo supersede` retires a replaced fact while keeping it on record; `hippo sleep` merges related memories and stores faded ones ready to restore.
It works with Claude Code, Codex, Cursor, Pi, OpenClaw, OpenCode, Gemini CLI, and any MCP client, imports notes from ChatGPT, `CLAUDE.md`, Cursor rules, Slack, and markdown, and needs Node.js 22.16 or newer.
It is made by kitfunso, a single author holding 1,271 commits against 124 by a Claude account and 19 by dependabot (GitHub API, as of 2026-11-25).

## Status

**Active and fast, with adoption ahead of independent discussion.**
793 stars and 46 forks as of 2026-11-25 (GitHub API), created 2026-03-15, pushed 2026-12-17, MIT, with 14 open issues and pull requests as of 2026-11-25 (GitHub API).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=kitfunso/hippo-memory&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=kitfunso/hippo-memory&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=kitfunso/hippo-memory&type=date&legend=top-left" />
</picture>

Latest release v3.25.1 (2026-12-15, npm in sync at 3.25.1 as of 2026-12-18); v3.25.0 (2026-12-14); v3.24.2 (2026-12-13, npm in sync at 3.24.2 as of 2026-12-14); v3.24.0 (2026-12-13, shipping the recorded December 12-to-13 pending batch) and v3.24.1 (2026-12-13); v3.23.1 (2026-12-11); v3.23.0 (2026-12-09, 101 commits over v3.22.0, shipping the recorded November 30-to-December 9 pending batch); v3.22.2 (2026-12-15, the first 3.22 cut npm received, published after v3.25.1); v3.22.0 (2026-11-30, 13,111 npm downloads from 2026-11-03 to 2026-12-02 as of 2026-12-03, recorded below); v3.19.0 (2026-11-26); v3.16.0 (2026-11-24) had npm in sync at 3.16.0 as of 2026-11-25, and 12,086 npm downloads in the trailing month (2026-10-23 to 2026-11-22); the releases endpoint's newest hundred entries reach back only to v1.26.0, a train past a hundred releases.

v3.24.0 (December 13) shipped the recorded December 12-to-13 batch (the 14 commits past v3.23.1): `hippo --help` now lists the twelve commands people use most, with the full 690-line listing behind `help --all` (about 250 tokens instead of about 11,600 for an agent reading the help), the command-mode prompt hook starts faster on the Node compile cache, and the batch's capture, store, and CI work rides along; v3.24.1 (December 13) makes sleep's conflict check faster on large stores (memories whose opening words cannot form either side of a conflict are skipped and opposite words are tested before word overlap, the same conflicts found) and requires a nearest-row read to name a scope unless it comes from the local key; v3.24.2 (December 13) makes the registered-workspaces list drop folders that no longer exist (a disconnected Windows drive or an ejected removable volume stays listed) and runs `npm run smoke:pack` in its own home folder. The five recorded December 14 commits shipped as v3.25.0 (December 14): `hippo init` asks once for a GitHub star (interactive terminals only), and a standing rule told through a compaction summary (`Rule:` prefix) now becomes a pin every project sees, saved without its label, pinned, and left off any project on the global store so a later "go" or "continue" in any folder recalls it, with a rule pin filling the pin budget only after every pin a person set and a rule that reads like an injected instruction saved as an ordinary row; v3.25.1 (December 15, npm in sync at 3.25.1 as of 2026-12-15) adds the pre-push hook (`scripts/git-hooks/pre-push` runs the `checks` job's steps plus the build, the test type check, and the declaration check six at a time, reading its step list from `ci.yml` so hook and CI cannot drift, skipping the networked dependency audit, a failed check stopping the push, and a hook error printing one line and letting the push through) and turns a new test file with no time in `tests/timings.json` into a coverage-job warning instead of a failure.
Maintenance on the older line followed: v3.22.2 (December 15, published after v3.25.1) is the first 3.22 release npm ever received, because the v3.22.1 tag's release run stopped at the audit check and never published; its body carries the secret-masking fix 3.22.1 had listed, and its allowlist drops the withdrawn picomatch advisory GHSA-fc5q-39xc-vjpf that GitHub pulled on November 19, so `npm audit` passes again. Nine commits sit past the v3.25.1 tag (December 15-to-17): one pilot route serving agents and people with a `/teams` page that shows results first (#1526), the `/teams` prefill link accepting `&amp;` between the keys (#1527), and a hippo-vs-mcp-memory-service comparison page (#1514).

The default branch moved on after v3.19.0 (November 27 to 29, unreleased): a Hermes Agent memory provider, roadmap Part XXVII with lessons from Raw-RAG (RR1 to RR4), a documented memory handoff from Claude Code to Codex and Cursor, a member or viewer reading its own audit rows, and the project write gate asked before an existing row changes.

v3.20.0 (November 29), v3.21.0, and v3.22.0 (November 30) followed the pending batch: one hippo agent plugin serves Claude Code, VS Code, and the Copilot CLI as an Agent Plugins 1.0 plugin (a root `plugin.json`, `mcp.json`, and Copilot hooks beside the unchanged Claude Code files), `hippo github backfill` can sign in as a GitHub App with a one-hour installation token limited to the repository and replaced before it expires (the private key read from a file, never from env), and with the Pushes webhook subscribed a revert commit or a CODEOWNERS change on the default branch becomes one memory linked to the commit or the named pull request.
The default branch moved on after v3.22.0 (December 1, unreleased): session links and delivery confirmations booked at session end, docker images rebuilt only for what a change touches, and the FTS top rows read first in word recall; the batch ran on through December 2, still unreleased: a lessons view in the dashboard, the Claude prompt hook answered from the running server, LoCoMo-Plus rows in the own-setup benchmark table, and team plans and prices shown on the site.
v3.17.0 (November 25) added four audit ops for SCIM group writes, v3.17.1 (November 25) kept the local key's flag on HTTP MCP writes so the operator's own writes reach the project write gate, v3.17.2 (November 25) closed a hole where promote on a shared store trusted the project in the request body (it now asks the project write gate with the row's stored origin project), v3.18.0 (November 26) added `serve({ sleep })` so a host store runs its own `POST /v1/sleep` (one at a time, 503 with Retry-After otherwise) and stopped the hippo.db consolidation child starting on a store without the `consolidation` group, and v3.19.0 (November 26) added `runConnectorCommand(ctx, argv)` on `hippo-memory/server`, which runs the `slack` and `github` CLI verbs on a caller's store with the CLI's own flags, help, and exit codes.
The project's own eval, with the plan registered before the run, reports repeated mistakes per 100 chances across 29 repositories falling from 84 with no memory and 26 with Claude Code's built-in memory to 12 with built-in plus Hippo, at 1.006 times the cost.
The README no longer carries the assembled benchmark table (it now points at hippo-memory.com/benchmarks, whose figures do not surface to a plain fetch this run, 2026-12-18). In the benchmark table its README assembled, Hippo's column leads on a few official setups (HaluMem at 70.23 medium and 65.99 long, PersonaMem v1 at 61.97, EverMemBench at 44.20) and trails named members on most OmniMemEval shared setups (LoCoMo 74.72 against MemOS 88.83, Cognee 83.48, and Hindsight 81.99; LongMemEval-S 83.84 against MemOS 89.20), and it scores 10 of 100 on MemFail's coexisting-facts test against Mem0's 35 of 100, figures standing as of their 2026-12-05 read.
The discussion footprint is one thread, the author's own 128-point Show HN (April 2026, 29 comments), where commenters question whether exponential decay catches a sharp migration and note the README never mentions the similarly named HippoRAG.

The pending November 30-to-December 6 batch (unreleased as of 2026-12-07, no release after v3.22.0, 45 commits past the tag): schema v66 session links, goal order, and drill pages with v67 keeping every superseded_by link inside one tenant, a session's delivery evidence read and outcomes attributed with links and confirmations booked at session end, a lessons view in the dashboard, clearer MCP tool and parameter descriptions, FTS ranking performance (top rows read first, per-phrase bm25 rows), and the Claude prompt hook answered from the running server.

## Strengths

- **No model on the default path**: capture and recall run without an LLM call or a network call, so the bill is zero and nothing leaves the machine unless you opt into an API embedder, a reranker, or model-read rule capture.
- Memory health is an explicit loop: pinning, outcome weakening, superseding, and sleep consolidation are commands you can run and inspect.
- Every memory has a markdown mirror you can grep, commit, and review, so the store stays readable without the tool.
- The repeat-mistake eval registered its plan before the run and publishes every figure.

## Cautions

- **The benchmark table is self-assembled**: Hippo trails named members on most shared setups, and the repeat-mistake study is the author's own.
- Capture by word patterns is narrow by design: what you did not phrase as a rule or an error is not captured.
- A single-author project with a near-daily release train and no writeup beyond its own launch thread.
- `hippo init` edits `CLAUDE.md` or `AGENTS.md`, installs hooks, schedules a daily job, and installs a 480 MB local embedder unless you pass `--no-embeddings`.
- The team server binds a key to a tenant, not to a project: any member key can name another project, a limit the README states itself.

## Pricing

Hippo is free and MIT with no account or API key.
Optional features that call an outside provider bill through it: API embedders, and a reranker the README prices at about $0.0004 a recall.
A team server shares one store over MCP with API keys and admin and member roles.
The commercial edition is priced as of 2026-12-03 on hippo-memory.com/teams: Team at £15 a developer a month billed yearly (10 developers minimum) adds single sign-on, a Postgres store, an admin view, and a holdout report, with a founding price of £10 for the first five teams who let the author write up their results; Enterprise from £30 a developer a month billed yearly (£12,000 a year minimum) adds SCIM provisioning, SIEM export, a signed image with an SBOM, and support terms; and a 90-day pilot for up to 50 developers costs £2,500, taken off the first year.
It is a separate package under a commercial licence from KITFUNSO LTD that runs on your own servers with the licence key checked offline, where the plan recorded on 2026-11-25 listed hosting and an SLA with no price.
As of 2026-12-18 the teams page leads with a free 7-day pilot on your own servers (a 14-day extension per the December 17 site commit), and the £ ladder no longer appears on the page this read, so the recorded terms stand as of their 2026-12-03 read.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-11-25 | Hippo | Baseline: free and MIT, no account or API key; provider-billed optional features (API embedders, reranker at about $0.0004 a recall); commercial edition planned and unpriced. | [README](https://api.github.com/repos/kitfunso/hippo-memory/readme) |
| 2026-12-03 | Free, Team, Enterprise, Pilot | Team introduced at £15 a developer a month billed yearly (10 developers minimum; founding price £10 for the first five teams), Enterprise from £30 a developer a month billed yearly (£12,000 a year minimum), and a £2,500 90-day pilot for up to 50 developers; Free stays £0 under MIT; the commercial edition was planned and unpriced on 2026-11-25. | [hippo-memory.com/teams](https://hippo-memory.com/teams/) |
| 2026-12-18 | Team, Enterprise, Pilot | The teams page now leads with a free 7-day pilot on your own servers (a 14-day extension per the December 17 site commit); the Team £15, Enterprise from £30, and £2,500 90-day pilot ladder recorded on 2026-12-03 no longer appears on the page this read. | [hippo-memory.com/teams](https://hippo-memory.com/teams/) |

## Compared to

- [File-based agent memory](../file-based-agent-memory/index.md): the free convention Hippo automates; files stay hand-curated, Hippo adds weakening, superseding, and consolidation.
- [claude-mem](../claude-mem/index.md): captures everything and pays tokens to compress it; Hippo captures only what reads as a rule or an error, with no model call.
- [deja](../deja/index.md): indexes the transcripts agents already wrote, so memory starts full; Hippo stores only what it captured since install but keeps strength and decay as first-class.

## Bottom line

**Recommended for a solo developer who corrects the same agent repeatedly and wants one readable, commit-able store shared by every agent on the machine, with no model bill.**
Not for anyone who needs retroactive memory of past sessions, per-project access control on a shared server, or benchmark numbers backed by an independent run.

## Changes

- 2026-11-25 - Created from the TeleAI source's 2026-11-23 additions, with the registered repeat-mistake eval set against the self-assembled benchmark table as the critical angle.
- 2026-11-27 - Recorded v3.17.0 through v3.19.0 (November 25-26): the SCIM group audit ops, the local key's flag kept on HTTP MCP, promote asking the project write gate with the row's own project, the host-supplied `sleep` on `serve`, and `runConnectorCommand` for the Slack and GitHub connector verbs.
- 2026-11-29 - Volatile re-verification: no release after v3.19.0; recorded the pending November 27-to-29 default-branch batch (the Hermes Agent memory provider, roadmap Part XXVII, the Claude Code to Codex and Cursor handoff doc, own audit rows for members and viewers, the write gate before row changes); the push date refreshed to 2026-11-29.
- 2026-12-01 - Recorded v3.20.0 (November 29), v3.21.0 (November 30), and v3.22.0 (November 30, npm in sync at 3.22.0): one hippo agent plugin serving Claude Code, VS Code, and the Copilot CLI as an Agent Plugins 1.0 plugin, `hippo github backfill` signing in as a GitHub App with a repository-scoped installation token replaced before it expires, and a revert commit or CODEOWNERS change becoming a memory linked to the commit; the pending December 1 default-branch batch (session links and delivery confirmations, docker and FTS reads) noted; npm downloads 13,335 (2026-11-01 to 2026-11-30); the push date refreshed to 2026-12-01.
- 2026-12-03 - Rotation re-verification with every cited URL re-fetched live (the api.github.com citations through authenticated gh api): the commercial edition priced, Team at £15 a developer a month billed yearly (10 developers minimum), Enterprise from £30 a developer a month (£12,000 a year minimum), and a £2,500 90-day pilot for up to 50 developers (new Price history row, Pricing rewritten from the plans page); no release after v3.22.0 (npm in sync at 3.22.0, 13,111 downloads from 2026-11-03 to 2026-12-02); the pending December 1-to-2 default-branch batch extended with the lessons view, the Claude prompt hook answered from the running server, and LoCoMo-Plus rows; the push date refreshed to 2026-12-02.
- 2026-12-05 - Rotation re-verification with every cited URL re-fetched live (the GitHub citations through authenticated gh api), the plans page re-read unchanged (Free £0, Team £15 a developer a month billed yearly, Enterprise from £30, the £2,500 90-day pilot) and npm in sync at 3.22.0; no default-branch commit since 2026-12-03 and no release after v3.22.0, no facts changed; the benchmarks and eval pages checked at liveness only.
- 2026-12-05 - Rotation claim-level re-read: the quoted benchmark figures re-read unchanged on the README table the note cites (the published benchmarks page carries the same setups), and the registered repeat-mistake result re-read on its dated document (14.9 points fewer repeat mistakes at a 1.006 cost ratio over 29 wave 1 runs); the benchmarks page now also publishes LoCoMo-Plus rows in the project's own setup.
- 2026-12-07 - Volatile re-verification: no release after v3.22.0; recorded the pending November 30-to-December 6 batch (schema v66 session links, goal order, and drill pages with v67 keeping every superseded_by link inside one tenant, delivery evidence and outcome attribution booked at session end, a lessons view in the dashboard, clearer MCP tool descriptions, FTS ranking performance, the Claude prompt hook answered from the running server); the push date refreshed to 2026-12-07.
- 2026-12-09 - Volatile re-verification: no release after v3.22.0; the December 8-to-9 default-branch batch is test-gate, ledger-property, and docs work with a rolldown single-bundle `bin/hippo.js` and a reports fix truncating only when rows were cut, with no memory behavior change; the push date refreshed to 2026-12-09.

- 2026-12-12 - Recorded v3.23.0 (December 9, 101 commits over v3.22.0, shipping the recorded November 30-to-December 9 pending batch: schema v66's delivery-ledger columns, session-end booking of the pull requests a session opened and the blocks its host showed, the served Claude prompt hook answering from a running `hippo serve`, the dashboard's `GET /api/lessons` Lessons view, and the rolldown single-bundle hook turn running about 3.5 times faster, with the MCP tool annotations added on top: `tools/list` giving every tool its four hints, five tools marked read-only (`hippo_assemble`, `hippo_conflicts`, `hippo_drill`, `hippo_peers`, `hippo_status`), `hippo_resolve` the only destructive) and v3.23.1 (December 11, a `No:` or `Yes, keep doing that:` correction now pinning as a rule when its reason arrives in a later sentence, capture reading the span from the label to the first sentence carrying a reason as one rule with the label stripped, and a reason-less span still pinning nothing so a one-off order stays a note); npm re-verified in sync at 3.23.1; the push date refreshed to 2026-12-12.
- 2026-12-13 - Volatile re-verification: no release after v3.23.1; recorded the December 12-to-13 default-branch batch (14 commits past the tag: a reversed rule the model picks in the same capture retired, `hippo --help` shortened with the full listing behind `help --all`, HTTP hook reads kept in order under a busy store, the CLI bundle start path and MCP image and compile cache fixed, ledger proofs and CI job-list pins from the Codex review, live tools restored with a perf rehearsal and tightened guards and timeouts, the checks test cuts restored with five tests fixed, post-merge review fixes for sleep, recall, and assemble, the HTTP prompt hook's second round taking about 4 ms off a turn, research scripts kept on the CLI store reach, and CI splitting slow PR jobs with dist built without the CLI check); the push date refreshed to 2026-12-13.
- 2026-12-14 - Recorded v3.24.0 (December 13, shipping the recorded December 12-to-13 batch: the twelve-command short help and the faster command-mode prompt hook), v3.24.1 (December 13, the faster sleep conflict check on large stores and the scoped nearest-row read), and v3.24.2 (December 13, the registered-workspaces list dropping gone folders, npm in sync at 3.24.2); the pending post-release batch recorded (5 commits: quiet init in a repository with no commits, UI request timeouts, the round 4 docs, the one-time GitHub star ask, and compaction summaries pinning standing rules); the Status lead moved from v3.23.1; the push date refreshed to 2026-12-14.
- 2026-12-15 - Recorded v3.25.0 (December 14, shipping the recorded five-commit pending batch: `hippo init` asking once for a GitHub star, and compaction-summary standing rules becoming cross-project pins that fill the pin budget only after person-set pins) and v3.25.1 (December 15, npm in sync at 3.25.1): the pre-push hook running CI's `checks` steps plus the build, type, and declaration checks from the `ci.yml` step list so hook and CI cannot drift, and a missing `tests/timings.json` entry downgraded to a coverage-job warning; the Status lead moved to v3.25.1 and the push date refreshed to 2026-12-14.
- 2026-12-17 - Recorded v3.22.2 (December 15, published after v3.25.1 as the older line's maintenance cut): the first 3.22 release npm received (the v3.22.1 run stopped at the audit check), carrying 3.22.1's secret-masking fix and dropping the withdrawn picomatch advisory GHSA-fc5q-39xc-vjpf from the audit allowlist; the pending batch recorded (9 commits past v3.25.1: the agents-and-people pilot route with a results-first /teams page #1526, the prefill link accepting &amp; between keys #1527, and the hippo-vs-mcp-memory-service page #1514); the push date refreshed to 2026-12-17.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched live (the repository API, the README and its commit history, the registry in sync at 3.25.1, the benchmarks and teams pages, the eval document, and the Show HN thread); the README's assembled benchmark table is gone (the README now points at hippo-memory.com/benchmarks, whose figures do not surface to a plain fetch this run) and the quoted figures stand as of their 2026-12-05 read; the teams page pivoted to a free 7-day pilot on your own servers with the £ ladder no longer appearing this read (Pricing rewritten, a Price history row, trailing-month npm downloads refreshed to 15,512 from 2026-11-18 to 2026-12-17); no release after v3.25.1 with the nine recorded commits still the batch past the tag; the push date stands at 2026-12-17.

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins
- [File-based agent memory](../file-based-agent-memory/index.md) - the convention Hippo automates
- [claude-mem](../claude-mem/index.md) - the capture-and-compress plugin it answers with a no-model path
- [deja](../deja/index.md) - the transcript index that starts full where Hippo starts empty
- [agentmemory](../agentmemory/index.md) - the other keyless local server shared across coding agents

## References

- https://api.github.com/repos/kitfunso/hippo-memory - repository metadata: 793 stars, 46 forks, created 2026-03-15, pushed 2026-11-24, MIT, 14 open issues and pull requests, as of 2026-11-25
- https://api.github.com/repos/kitfunso/hippo-memory/readme - install behavior, capture, recall, outcomes, sleep consolidation, the repeat-mistake eval, the benchmark table, the team server limits, and the cost FAQ
- https://github.com/kitfunso/hippo-memory/releases/tag/v3.16.0 - the latest release notes (2026-11-24)
- https://api.npmjs.org/downloads/point/2026-10-23:2026-11-22/hippo-memory - 12,086 downloads in the trailing month
- https://registry.npmjs.org/hippo-memory/latest - version 3.16.0, MIT, Node.js 22.16 or newer
- https://hippo-memory.com/benchmarks/ - the published benchmark pages
- https://github.com/kitfunso/hippo-memory/blob/master/docs/evals/2026-11-08-z0-round3-result.md - the registered repeat-mistake result
- https://hn.algolia.com/api/v1/items/47667672 - the 128-point Show HN thread and its skeptical comments (April 2026)
- https://api.github.com/repos/kitfunso/hippo-memory/contributors - the single-author commit distribution
- https://github.com/kitfunso/hippo-memory/releases/tag/v3.22.0 - the v3.22.0 release notes (published 2026-11-30), with v3.20.0 and v3.21.0 on the two days before
- https://hippo-memory.com/teams/ - the plans and prices page: Free £0, Team £15 a developer a month billed yearly, Enterprise from £30, and the £2,500 90-day pilot, as of 2026-12-03
