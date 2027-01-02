---
title: Hippo Memory
created: 2026-11-25
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, memory, agent-memory, coding-agents, mcp, local-first, open-source]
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

**Active.**
Pushed 2027-01-01, with 9 commits sitting past the v3.46.0 tag (December 31).
14 open issues and pull requests as of 2026-11-25.
Latest release v3.46.0, published 2026-12-31.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=kitfunso/hippo-memory&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=kitfunso/hippo-memory&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=kitfunso/hippo-memory&type=date&legend=top-left" />
</picture>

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
As of 2026-12-18 the teams page leads with a free 7-day pilot on your own servers (a 14-day extension per the December 17 site commit), and the £ ladder recorded on 2026-12-03 no longer appears on the page.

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
- 2026-12-22 - Recorded v3.26.0 (December 20) and v3.27.0, v3.28.0, and v3.29.0 (December 21, published after the December 18 rotation read no release after v3.25.1, the lead moved): v3.26.0 adds the hippo-vs-mcp-memory-service comparison page (facts taken from the mcp-memory-service README of December 14) and moves CI testing to the lander, v3.27.0 takes `--global` on every `hippo card` subcommand and the dashboard so every agent on a machine shares one board and puts the board on your phone over Tailscale, v3.28.0 adds `hippo ask create` and `hippo ask list` so an agent files a question of one kind (choice, text, or gpu) for the owner to answer, with the additive agent_asks migration v68, and v3.29.0 records the calling agent's id on every recall trace (schema v69's nullable actor column and the superseded_by index, with hippo-enterprise 0.4.6 refusing stores above v67); 4 commits sit past the tag (December 21-to-22: a saved note keeping the scope of what its session read, prepared as 3.30.0 #1568, and /teams naming who recalled the picked memory, waiting on enterprise 0.4.7); the push date refreshed to 2026-12-22.
- 2026-12-23 - Recorded the v3.30.1 through v3.33.0 train (December 22 to 23, published after the December 22 pass read the train at v3.29.0 with 4 commits past the tag, the lead moved; v3.30.0 was tagged but never published to npm, the recorded #1568 scope item shipping through v3.30.1): v3.30.1 runs migration v70 once after the upgrade (the private_reads table, hippo-enterprise 0.4.7 refusing stores above v69) and has `hippo_remember` asking who can see a note after a restricted read or save, v3.31.0 lets you type your own answer to an ask on the board, v3.32.0 opens the review queue to a team with `hippo-memory/store-kit` exporting each kind's columns, version rule, and audit rows and a project write gate naming the scope a note lands in, and v3.33.0 moves the review queue into the dashboard with `review.enabled` sleep holding each merge for a person; npm re-verified in sync at 3.33.0 with zero commits past the tag; the push date refreshed to 2026-12-23.
- 2026-12-26 - Volatile re-verification: recorded the v3.34.0 through v3.39.1 train (December 23 to 26, seven releases published after the December 23 pass read the train at v3.33.0, the lead moved): v3.34.0's git-mined lesson listing with `hippo reject` and admin-approved backfill imports, v3.35.0's approval-gated team-server promotion, v3.36.0's parent-folder store stop, v3.37.0's MCP 2026-07-28-only client support, v3.38.0's DolphinBench tokens-per-solved-test reporting, v3.39.0's dogfood fix release, and v3.39.1's Slack and GitHub deletes-and-edits fix with the optional `removed` field; npm re-verified in sync at 3.39.1 with zero commits past the tag; the push date refreshed to 2026-12-26.
- 2026-12-27 - Volatile re-verification: recorded v3.40.0 (December 27, published after the December 26 pass read the train at v3.39.1, the lead moved): `hippo rules build` distilling the rules you typed to Claude Code onto one page every new session starts with (first 2,200 tokens at session start, drop and forget commands, dry-run sizing), no schema change; the stale December 23 npm fragment (3.33.0) beside the newer records removed; npm re-verified in sync at 3.40.0 with zero commits past the tag; the push date refreshed to 2026-12-27.
- 2026-12-28 - Volatile re-verification: no release after v3.40.0 (npm re-verified in sync at 3.40.0); the pending batch grew to 8 commits past the tag (December 27-to-28: the comparison and local-memory site pages, the privacy-page Paddle note, and the .hippo-in-git pull fix #1658); the push date refreshed to 2026-12-28.
- 2026-12-29 - Volatile re-verification: recorded v3.40.1 (December 28, published after the December 28 pass read the train at v3.40.0, the lead moved, npm in sync at 3.40.1): the recorded site pages shipped (the /local-memory/ page and the /vs/agentmemory comparison page), the 57-functions lit-house home page, the KITFUNSO LTD copyright line with the licence still MIT, and the .hippo-in-git pull fix #1658; five commits sit past the tag; the push date refreshed to 2026-12-29.
- 2026-12-30 - Volatile re-verification: recorded the v3.41.0-to-v3.43.0 train (December 29-to-30, published after the December 29 pass read the train at v3.40.1, the lead moved, npm in sync at 3.43.0): per-project note and session isolation with the `--cross-project` opt-in and the schema-71 move (v3.41.0), the recall line rewired so an agent looks cross-project only when asked (v3.41.1), import pin-and-date preservation and deleted-folder rules (v3.42.0), and the Slack privacy change with wider key masking and six admin audit ops (v3.43.0); zero commits past the v3.43.0 tag; the push date refreshed to 2026-12-30.
- 2026-12-31 - Volatile re-verification: recorded the v3.44.0-to-v3.45.1 train (December 30, published after the December 30 pass read the train at v3.43.0, the lead moved, npm in sync at 3.45.1): Codex pre-shortening capture and live Cursor chat hooks with the example company server.json (v3.44.0), v3.45.0 tagged but never published to npm, and reply-end saves keeping a chat that dies, with the plugin train at 0.9.0 needing hippo 3.45.1 (v3.45.1, shipping v3.45.0's content); 7 commits sit past the tag; the push date refreshed to 2026-12-31.
- 2027-01-01 - Volatile re-verification: recorded v3.46.0 (December 31, published after the December 31 pass read the train at v3.45.1, the lead moved): a deleted note staying deleted in the writer's own store with schema step 73, and card-comment handling reworked; 9 commits sit past the new tag (December 31); the push date refreshed to 2027-01-01.

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins
- [File-based agent memory](../file-based-agent-memory/index.md) - the convention Hippo automates
- [claude-mem](../claude-mem/index.md) - the capture-and-compress plugin it answers with a no-model path
- [deja](../deja/index.md) - the transcript index that starts full where Hippo starts empty
- [agentmemory](../agentmemory/index.md) - the other keyless local server shared across coding agents

## References

- https://api.github.com/repos/kitfunso/hippo-memory - repository metadata: created 2026-03-15, pushed 2026-11-24, MIT, 14 open issues and pull requests, as of 2026-11-25
- https://api.github.com/repos/kitfunso/hippo-memory/readme - install behavior, capture, recall, outcomes, sleep consolidation, the repeat-mistake eval, the benchmark table, the team server limits, and the cost FAQ
- https://registry.npmjs.org/hippo-memory/latest - the npm package: MIT, Node.js 22.16 or newer
- https://hippo-memory.com/benchmarks/ - the published benchmark pages
- https://github.com/kitfunso/hippo-memory/blob/master/docs/evals/2026-11-08-z0-round3-result.md - the registered repeat-mistake result
- https://hn.algolia.com/api/v1/items/47667672 - the 128-point Show HN thread and its skeptical comments (April 2026)
- https://api.github.com/repos/kitfunso/hippo-memory/contributors - the single-author commit distribution
- https://hippo-memory.com/teams/ - the plans and prices page: Free £0, Team £15 a developer a month billed yearly, Enterprise from £30, and the £2,500 90-day pilot, as of 2026-12-03
