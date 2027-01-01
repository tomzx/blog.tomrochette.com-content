---
title: OpenAPPA
created: 2026-10-07
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, control-planes, information-flow-control, policy-enforcement, prompt-injection, rust, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers who need sensitive data to stay inside an authorized audience even when the agent is prompt-injected, and who can accept a preview-stage engine.
  Assumes you know what information-flow control and a reference monitor are.
---

OpenAPPA (archestra-ai/OpenAPPA) is an MIT-licensed Rust policy engine, built on the APPA information-flow algebra, that labels everything an agent reads with an audience and trust level and checks every tool call against declarative TOML policy before it runs.

**Its argument is that you cannot prompt-inject an algebra: instead of classifying intents or matching blocked patterns, the engine tracks where data came from and derives each decision from the trajectory's label, so the same event log always yields the same verdict.**

## What it is

Policy is one `appa.toml` describing data sources, audiences, trust levels, and authorities; every trajectory carries a security label (audience × trust) that only narrows as the agent reads.
The engine runs in-process or as a sidecar, decides from the event log alone with no network or file calls, and answers a block with a machine-readable remedy plan: sanitizers that redact a payload so it can flow to a wider audience, one-action authorities, or a disposable child branch that absorbs untrusted reads without poisoning the parent trajectory.
A Claude Code plugin (`appa plugin install claude-code`) is the fastest integration, and the sponsor's Archestra LLM proxy implements the same enforcement for any agent that talks to a model through it, including Claude Code, Claude Desktop, Cursor, Codex, OpenCode, Copilot CLI, and n8n.
`appa describe --check` and `appa replay` validate policy coverage in CI, so a team can block merges that leave tool paths uncovered.
Recorders shipped in v0.39.0 (2026-11-08, PR 790): a file-tracker keeps a label on every file, so a secret copied into another file keeps its label in every later session, and each Claude Code Bash call declares its input files, output files, and network hosts and runs inside Claude Code's own sandbox; the runtime preload is pinned to Claude Code 2.1.266 at its last full read (2026-12-29; the 2026-12-30 fetch finds the README rewritten as a short page carrying no recorder detail), network hosts carry no label effect yet, and the change is breaking (the old file-tracking configuration and MCP tools are removed).

## Status

Active and fast-growing for its age: 1,561 stars and 66 forks as of 2026-10-14 since creation on 2026-08-18, the default branch pushed 2026-12-31 (its newest commits the archestra rule for the secret request tool, #1205, and the service account owned-resources tool rule, #1203, after the breaking google-workspace refactor dropping the commands from the Annotators' hint, #1196, after the 0.53.0 release chore (#1164) and the yell feature sending reports to a Sentry project, #1185, after the custom-battery guide streamlined with visual figures, #1171, the Google Workspace clarification that a loading formula in a table counts as reading the file, #1183, the installer finishing when SHELL or HOME is unset, #1174, the SafeBash cancellation stopping the sandboxed command, #1180, and the kagent-adk fix closing only the run whose runner ended, #1179, after the appa battery gaining MCP schema and validation checks, #1170, and the data rules made final to catch content that loads an address, #1172, after the breaking fix naming the arguments a review's approval releases, #1156, and the breaking Google Workspace check confining Drive reads and writes to who can open the file, #1153, after the dependency bump of Go, x/net, the DHI Python base, npm-12, and brace-expansion in images, #1145 of 2026-12-21, after the release chore minting the updater App token through workload federation, #1144, and the multi-user target for Google Drive reads, #1139, of 2026-12-20, after the Claude Code adapter fixes checking a subagent's return instead of scanning for maxTurns, #1140, and giving SafeBash read-only defaults with alerts on canary failures, after the 2026-12-16 engine fix judging a declaration's currency in the menu where the decision lands, #1126, beside refuting an unanswerable recipient check at once and blocking an unconfigured audience argument, after the 2026-12-15 replay fix keeping recorded decisions instead of deciding them again, #1125, and the release-workflow dependency bumps of the archestra-ai/.github actions, #1117, #1120, #1122, and #1123, after the 2026-12-14 commit bringing the usage-report tools under rules, #1106, after the 2026-12-13 fix saying only that policy refused a call when no remedy is offered, #1105, and the 2026-12-12 refactor removing unused playground components, Rust APIs, and benchmark code, #1104, after the 2026-12-11 fixes stopping a reviewer report of a narrowing the agent accepts, #1103, persisting body-detached view checkpoints in PostgreSQL, #1101, and failing a recipient check over an audience level nothing can answer instead of an unrecorded integrity denial, #1099, and the 2026-12-10 runtime fix avoiding full history replay on long tool sessions, #1097), with 44 open issues and pull requests (4 issues and 40 pull requests by the search API) as of 2027-01-01 (39 with 3 issues and 36 pull requests on 2026-12-29, 31 with 28 on 2026-12-28, 40 with 37 pull requests on 2026-12-25), the release train moving to v0.52.0 (2026-12-23, the battery checking Drive files itself with each person's own Google login, breaking for google-workspace, after v0.51.0 the same day breaking the Rust RemedyOutcome fields with offers and review on NoAnswer and denied_by on Declined, after v0.50.0 (2026-12-20, the releases list now carrying it beside the breaking StepOutcome::Mismatch reasons field the rc line carried, after the breaking v0.48.0 of 2026-11-26), positioned as a preview and an RFC where config and wire surfaces may break without shims.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=archestra-ai/OpenAPPA&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=archestra-ai/OpenAPPA&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=archestra-ai/OpenAPPA&type=date&legend=top-left" />
</picture>

**The formal claim has an actual paper behind it: APPA (arXiv 2607.24625, revised 2026-08-26) proves no-laundering and recovery-containment invariants and reports 6,600 benchmark episodes, and the work was accepted to the NeurIPS 2026 Workshop on Agents in the Wild.**
The community footprint is still thin (a 2-point, zero-comment HN thread on 2026-10-01), and every benchmark number is self-reported, though the suites (Bench-Corp, AgentThreatBench, Tau) are public and the baselines are named.

## Strengths

- Deterministic decisions computed from the event log alone are auditable in a way classifier-based auto-modes cannot be, since the same log always produces the same verdict.
- The remedy-plan design is the interesting part: blocks come with legal continuations (sanitizers, authorities, subagent isolation), which is how guarded runs complete 88 to 90 percent of tasks while recording zero successful attacks across 1,320 evaluations.
- Token overhead is measured rather than asserted: 4.22 percent over stock on Tau Bench.
- Policy coverage is checkable in CI, so completeness is provable before merge instead of asserted after an incident.

## Cautions

- Preview and RFC: config and wire surfaces may break without shims, so pin deliberately and read the changelog before upgrading.
- Development is sponsored by Archestra, whose proxy is the flagship integration; vendor neutrality is a design stance, and the benchmark baselines (Microsoft FIDES, Claude auto mode) are configured by the sponsor.
- The Claude Code plugin is described by the project itself as a playground, not the product, so production enforcement today means the Archestra proxy or an embedded runtime.
- Utility collapses without the recovery machinery: one Bench-Corp ablation falls from 88 percent completion to 35 percent without guided recovery, so evaluate with recovery enabled or expect stalls.

## Pricing

MIT licensed and free.
The sponsor's Archestra platform is a separate open-source project with its own commercial offering; no OpenAPPA-specific prices exist.

## Compared to

- [Veto](../veto/index.md): both are local-first gates, but Veto matches actions against YAML rules while OpenAPPA tracks data flows and labels; choose Veto for rules about specific actions, OpenAPPA when the threat is exfiltration of anything the agent read.
- [Microsoft Agent Governance Toolkit](../microsoft-agent-governance-toolkit/index.md): the toolkit wraps calls with policy, identity, sandboxing, and audit across five languages; OpenAPPA is single-purpose and deeper on the data-flow axis.
- [CrowdStrike Falcon Guardian](../crowdstrike-falcon-guardian/index.md): the endpoint-commercial answer to the same exfiltration problem; OpenAPPA runs in your process instead of your sensor estate.

## Bottom line

**Recommended for teams whose dominant risk is sensitive data reaching unauthorized destinations, who can live with a preview engine and want deterministic, CI-checkable policy.**
Not for teams that need budgets, org models, or fleet approvals, because OpenAPPA deliberately governs data flows, not agent organizations, and not for anyone who requires a stable 1.0.

## Changes

- 2026-10-07 - Created from the entrant scan (an HN surfacing cross-checked against the awesome-ai-governance list), profiling the APPA information-flow engine.
- 2026-10-13 - Release train moved to v0.32.0 (2026-10-13); scale refreshed (1,554 stars, pushed 2026-10-13).
- 2026-10-16 - Release train moved to v0.34.0 (2026-10-14) and the stale v0.31.1 release reference corrected.
- 2026-10-19 - Release train moved to v0.35.1 (2026-10-18).
- 2026-10-21 - Release train moved to v0.37.0 (2026-10-20, two stable releases that day).
- 2026-10-30 - Rotation re-verification: every reference re-fetched (README, the three site pages, the APPA paper, the HN thread, the repository and releases APIs), with no drift: v0.37.0 still the latest release, the paper and benchmarks unchanged, and the HN thread still 2 points with zero comments; only the push date moved.
- 2026-11-01 - Release train moved to v0.38.0 (2026-10-31, a breaking change: an external authority reads "required" for a restricted audience as an array of reader entries, not a number) and v0.38.1 (2026-11-01, denial and remedy messages naming the authority, trust, or audience involved, and a running subagent's spawn kept open across a turn end).
- 2026-11-07 - Added the recorders line to What it is: the breaking engine change merged 2026-11-06 (PR 790) replaces the runtime file ledger with recorders and a file-tracker, so files keep their security label across sessions and Claude Code Bash calls run confined to declared files and hosts, with the preload pinned to Claude Code 2.1.266, network hosts accepted as an unlabeled leak, and OpenCode and Amp support landing in separate pull requests; no release carries it yet.
- 2026-11-08 - Release train moved to v0.39.0 (2026-11-08, a v0.39.1 tag landing the same day without a release page): the recorders change shipped, making it a breaking release that removes the old file-tracking configuration, the appa_*_file MCP tools, and the file-process backend flag, with build provenance now verified through gh on install.
- 2026-11-11 - Release train moved through v0.40.0 (2026-11-08, the sponsor's Archestra proxy labels the LLM log tools), v0.40.1 (2026-11-09, the Claude Code default policy no longer routes through the file-tracker), and v0.41.0 (2026-11-10, a glob entry now includes every policy file in a folder), to v0.42.0 (2026-11-10, a website feature); the counters refreshed (39 open issues and pull requests, pushed 2026-11-11).
- 2026-11-15 - Release train moved to v0.43.0 (tagged 2026-11-15, release page pending at re-check): OpenCode background subagents with checked delivery and collection, selector patterns that list alternatives with `|`, typed review scopes, authority `except_tags` with stock approve plans applied and recorded at the block, LLM-sanitizer benchmarking through the production consult path, event-log reads now verifying stored policy bytes, and breaking runtime changes (a RemedyRefusal `Unanswered` variant when an annotator gives no answer, and `RemedyAttempt` declarations for embedded remedies); the release also matures the kagent integration (charts, plugin package, docs) and attests each release image's SBOMs; the counters refreshed (35 open issues and pull requests, pushed 2026-11-15).
- 2026-11-18 - The v0.43.0 release page published and v0.43.1 (2026-11-16) landed as a dependency-only patch (a CI action bump) with no engine changes; the counters refreshed (43 open issues and pull requests, pushed 2026-11-18).
- 2026-11-20 - Release train moved to v0.44.0 (published 2026-11-18): the sponsor proxy's tuner tools are ruled by policy, the runtime holds a stop while a call the gate did not answer is still running, annotators evaluate complete shell commands, and SQLite log snapshots are reused for faster cold starts; the counters refreshed (39 open issues and pull requests, pushed 2026-11-20 with unreleased MCP-server-rules work).
- 2026-11-22 - Release train moved through v0.45.0 (2026-11-20: an Amp orb's shell, files, and egress confined through APPA, the appa-guide newcomer setup flow, the sponsor proxy's MCP server rules tools ruled by policy, a subagent's return deferred to the parent's decision at its stop, and the OpenCode plugin with a sandboxed appa_safebash), v0.46.0 (2026-11-20, breaking: a RemedyRefusal ApprovalPending variant, and a block's offers pinned as data in the offer-line contract), and v0.46.1 (2026-11-21: a non-root demo-tools image and the release publisher's fixed malware scan), with the v0.47.0 tag landed and its release page pending at re-check; the counters refreshed (38 open issues and pull requests, pushed 2026-11-21).
- 2026-11-25 - The v0.47.0 release page published (2026-11-22): hardened base images for the published runtimes and the kagent Go runtime, plus a Rig core and agent upgrade to 0.46, with no engine change recorded; the counters refreshed (34 open issues and pull requests, pushed 2026-11-24).
- 2026-11-27 - Rotation re-verified, every cited URL re-fetched and live (the repository and releases APIs read through `gh api` after the unauthenticated API answered 403); the release train moved to v0.48.0 (2026-11-26, breaking): hook decisions DenyCall, Block, and ReplaceOutput carry typed outcomes, Refuse and RemedyOutcome::NoAnswer carry a retry, SessionStart carries settings, and a tool call whose annotator gives no answer is now a deny_call deciding on missing_fact (HTTP 200) instead of a refuse with annotation_refused (409), with the Python binding no longer raising AppaError on annotator failure, xmemory rules for memberships, API keys, schema checks, and the context pack, and a withheld result whose bound sanitizer a later revision no longer applies; the stale releases reference corrected from v0.37.0; the counters refreshed (30 open issues and pull requests, pushed 2026-11-27).
- 2026-12-03 - No release past v0.48.0; the default branch pushed 2026-12-01 and 2026-12-02 with dependency bumps (the coupled Rig crates to 0.47.1, rusqlite, semver, and node-forge); the counters refreshed (33 open issues and pull requests as of 2026-12-03).
- 2026-12-07 - No release past v0.49.0; the default branch pushed 2026-12-06 with the Issue Triage agent's CI start (#1072), the repository pushed 2026-12-07 off it, and the open counters moved to 36 issues and pull requests, 7 of them issues.
- 2026-12-11 - No release past v0.49.0; the default branch pushed 2026-12-10 with a runtime fix avoiding full history replay on long tool sessions (#1097); the counters hold at 37 open issues and pull requests, 7 of them issues.
- 2026-12-17 - Full rotation re-verification: every cited URL re-fetched and live (the three openappa.com pages serving through the www redirect, the arXiv abstract, the releases API read through `gh`, and the HN thread's item page 419 to the scripted fetch with its Algolia item API answering 200, the standing wall); no release past v0.49.0 with the default branch pushed 2026-12-16 (the #1126 engine fix judging a declaration's currency where the decision lands beside the unanswerable-recipient and unconfigured-audience refusals, after the 2026-12-15 replay fix #1125); the counters refreshed (33 open issues and pull requests, 7 of them issues and 26 of them pull requests).
- 2026-12-23 - Volatile refresh: unreleased default-branch work added the breaking Google Workspace check confining Drive reads and writes to who can open the file (#1153) and the breaking fix naming the arguments a review's approval releases (#1156), with no release past v0.50.0; the counters refreshed by type (3 open issues, 28 open pull requests as of 2026-12-23).
- 2026-12-29 - Volatile refresh: the default branch moved to the 0.53.0 release chore (#1164) and the yell feature sending reports to a Sentry project (#1185) with the release train holding at v0.52.0; the counters refreshed by type (3 open issues, 36 open pull requests as of 2026-12-29).

- 2027-01-01 - Volatile refresh: the default branch moved to the archestra rules for the secret request tool (#1205) and the service account owned-resources tool (#1203); the counters refreshed by type (4 open issues, 40 open pull requests as of 2027-01-01).

## See also

- [Control Planes Feature Matrix](../control-planes-feature-matrix/index.md) - the category comparison this note joins
- [Veto](../veto/index.md) - the action-rule kernel this complements on the data-flow axis
- [Microsoft Agent Governance Toolkit](../microsoft-agent-governance-toolkit/index.md) - the broad multi-language policy alternative
- [An Agent Is Only as Safe as Its Worst Tool Call](../../../an-agent-is-only-as-safe-as-its-worst-tool-call/index.md) - the corpus argument for gating the call

## References

- https://github.com/archestra-ai/OpenAPPA - README: the algebra, remedy plans, integrations, benchmarks summary, license; re-read 2026-12-28 the tagline now reads Deterministic guardrails that don't break agents with how-it-works and policy-reference links, the remedy phrasing no longer in the README and kept at its last full read
- https://api.github.com/repos/archestra-ai/OpenAPPA - stars, forks, creation and push dates as of 2026-10-11
- https://openappa.com/ - the flow-tracking argument, the label model, remedy plans
- https://openappa.com/evaluation - the 1,320-episode results, the FIDES and auto-mode comparisons, token overhead, ablations
- https://openappa.com/archestra - the sponsorship statement and the proxy-level integration
- https://arxiv.org/abs/2607.24625 - the APPA paper: invariants, recovery containment, 6,600 episodes, NeurIPS workshop acceptance
- https://api.github.com/repos/archestra-ai/OpenAPPA/releases - v0.48.0 (2026-11-26), the latest release
- https://news.ycombinator.com/item?id=49918330 - the 2-point, zero-comment thread, the thin community signal
