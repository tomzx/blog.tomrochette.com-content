---
title: Vestige
created: 2026-10-17
updated: 2026-12-19
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, control-planes, policy-enforcement, receipts, memory, open-source, llm=glm-5.4]
readability: 3
audience_notes: >
  Developers who run Claude Code or OpenClaw on their own machine and want a fail-closed gate that stops destructive commands and records what it decided, and who are weighing the freemium guards.
  Assumes you know what a PreToolUse hook is and that a hash chain is not a digital signature.
---

Vestige (samvallad33/vestige) is an AGPL-3.0 local fail-closed runtime firewall for AI agents: a PreToolUse hook gate called Operator Lite that judges each tool call against 30 deterministic rules before it runs (42, 27 blocking and 15 shadow, when the gate's own README was last read on 2026-11-27), and a signed append-only log called Strata that records a receipt for every decision the gate and the memory server make.

**The project is also a pivot case study: it launched in July 2026 as a queryless memory layer for agent fleets, rebuilt its store as the Strata receipt log in v4.0.0, and shipped the execution gate as the headline product in v4.2.0, so the memory layer is now the supporting cast of an action firewall.**

## What it is

Operator Lite 0.3.10 is the repository's stdlib-only Python gate core, pinned beside the Operator gate that `vestige init --guard` installs when no gate file exists (Operator 6.2.1, 102 STOP rules, OP-000 through OP-114 with OP-086 through OP-097 and OP-100 reserved, an existing gate left as it is), and the reference says classification calls no model and opens no network connection.
The reference describes the Lite core as blocking from install with 30 rules, reading the shell commands inside `python -c` and `node -e` code, and seeing through wrappers such as `sudo -u root`, `env -S`, and `busybox`; the standalone README that documented `operator-gate replay` and the 42-rule table was removed from the default branch after 2026-11-27, leaving the gate's tests and package directories under `operator-lite/`.
The built-in rules are 27 STOP rules (OP-000 to OP-025 plus the owner's planted canary), covering gate self-edits, workspace and root deletion, wiping the Vestige store or the agent's own transcripts and shell history, blind recursive deletes, history destruction, force-pushes to shared branches, unreviewed publishes, paid deploys and infrastructure teardown, destructive SQL, persistence and scheduler installs, reverse shells, cloud-metadata endpoints, unrestorable loss, machine wreck, repo code run through git options, vulnerable writes, agent arming, piped downloads, harmful chains, a second spelling of a stopped action, found keys, protected files, remote deletes, a runaway brake, and the watch turnover after each compaction; the 15 shadow flags cover work-loss git operations, secret writes, persistence, and MCP argument exfiltration.
The parser canonicalizes commands before risk tagging, so quote reassembly, `$IFS`, `$(echo rm)` as the program, ANSI-C escapes, base64-decoded pipelines, brace and glob expansion, subshell time-bombs, and heredocs are decoded and judged; a 50-case GuardFall bypass corpus must pass 50 of 50 in CI.
Ports beyond Claude Code cover OpenClaw (a ClawHub plugin), Cursor, OpenCode, Gemini CLI, Windsurf, and Cline, on macOS, Linux, and newer Windows.
Behind the gate sits the memory server: four local binaries serving an MCP endpoint where every write is gated and returns a receipt against the Strata signed append-only log, with `causal_walk` and `vestige prove` tracing a failure backward over recorded edges to a commit and testing the lead against your own test suite.
Since v6.0.0 a `reflex` tool, called by the agent's own hooks rather than listed in the tool schema, carries every hook firing to that server: each gate receipt is verified against the digest chain and saved as a stop memory tied to its rule and told to the stopped agent once, every firing lands in a hash-chained Hook Ledger, failed calls are paired with the fix that later succeeded, and a context manifest folds memories the agent already holds out of later results.
v7.0.0 (2026-11-25) widens the enforcement side: fail-closed mid-session execution leases on the PreToolUse and PostToolBatch hooks, five zero-cloud GitHub PR bots (a causal gate, a Unicode and secret shield, an ablator, a bisector, and a hygiene bot) with native SARIF 2.1.0 output, and the `vestige card`, `vestige shield`, and `vestige pr-audit` commands, while most of the release is the zero-vector causal retrieval engine behind the gate, with self-measured benchmark tables.
v7.1.0 (2026-11-29) replaces the per-call Python hook subprocesses with the standalone `vestige-hook` native Rust binary across all 24 host hook integrations, which the changelog credits with 3.6 to 19.3 times lower hook preflight and `memory_hook` latency on live workstations, and rewrites the README as a memory-server page (the one-command `npx @vestige/init` install, the recall and anti-spiral pitch, six tools, benchmark tables) with the firewall framing gone.
The single-maintainer paid tier, Vestige Operator, is a closed archive sold once for $149 with a 30-day refund and every later version included, adding owner-written laws, a Board view of stops, the weekly Letter, onboarding, and one record of stops across every session, host, and agent CLI on the machine; the free gate's second-spelling rule keeps its memory per session, and the upgrade command verifies the archive's SHA-256 before unpacking it.

## Status

Active and fast-moving: 651 stars and 72 forks as of 2026-10-18, with 6 open issues and 1 open pull request as of 2026-12-19 (2 open issues and no open pull requests on 2026-12-17, 2 open issues and 1 open pull request on 2026-12-16, 56 open issues and no open pull requests on 2026-12-15 before another maintainer mass-close, 50 on 2026-12-13, 27 on 2026-12-10, 3 on 2026-12-05 after the maintainer mass-closed its own wave-tracking issues on 2026-11-18 and cleaned up further), created 2026-01-25, with v7.2.1 (2026-12-10, forensic hardening unifying the four gates across embedded quote and backslash breakouts and invisible-Unicode smuggling, beside Strata checkpoint crash-recovery fixes) the latest tagged release after v7.2.0 (2026-12-09: mandatory DecisionWhy rationale with offline counterfactual blocking against previously rejected alternatives, nine external-audit bypasses closed with SubagentStop quarantine wired across the 24 runtime adapters, zero-nudge hard gates, and an optional loopback-only Vestige-SEED v3.0 guard provider, beside the Gendlin Focusing loop and Pantheon chassis naming), after v7.1.1 (2026-12-03, packaging the active O(1) memory-compiled rule engine of PR #864, Iron Wall lint hardening, and frontier local retrieval upgrades), and the default branch's latest commit on 2026-12-18 (the owner referee lock, CODEOWNERS, workflow, audit-hardening, and test-lock chore, after the same-day Tier-0 and Tier-1 security hardening with 4-range scan normalization, cold-start hook IPC budgets, and WASM bindings, after the 2026-12-17 iron-wall nervous-system cutover commit passing gates 1 and 2 with 8 of 9 crates green, after the nervous-system cutover merge #952 executing sections 1 through 6 of the project's own cleanup-and-cutover blueprint while preserving its protected fences and security contracts, after the preinvocation recall merge #951: lexical overlap required on topic queries so date-only matches cannot hijack recall, a stem prefilter past the 256-node cliff, repository isolation, and an abstention floor, after the v7.2.1 CI and supply-chain fixes #949 and the 2026-12-15 commits implementing V9 through V13 deterministic cognitive governors with CognitiveKernel wiring and remediating four-agent security, crypto, cognitive, and CI audit findings for v7.2.1).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=samvallad33/vestige&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=samvallad33/vestige&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=samvallad33/vestige&type=date&legend=top-left" />
</picture>

The pivot timeline comes from the changelog: the Show HN of 2026-07-21 introduced the project as a queryless memory layer, v4.0.0 (2026-09-30) moved every write onto the gated Strata log and removed embeddings and SQLite from the default binaries, and v4.2.0 (2026-10-06) shipped Operator Lite as a standalone gate alongside the $149 Operator tier.
**The community footprint is thin: the only discussion I found is that 4-point Show HN thread, whose three comments are friendly chatter with zero technical critique, so there is no independent security review and no adversarial read of the parser claims anywhere.**
The changelog's own security entries are the closest thing to review evidence: they record a dashboard API that any web page could POST to before 4.1.0, a command-injection path through an untrusted checkout's git config, and credential keys stored unblocked before the 4.1.x gate, all found and fixed by the maintainer rather than by outsiders.

## Strengths

- Watching before trusting survives the switch to block-by-default: `replay` scores a month of your own history through the same rules without executing it and drafts candidate laws from what it saw, and `mode shadow` still turns blocking off when you want it.
- The boundary section is candid where it costs: receipts are hash-chained digests rather than signatures, the gate only blocks what is routed through hooked tools, and parse failures fail open except for plainly destructive text.
- The obfuscation-resistant canonicalizer and the 46-case GuardFall corpus give the parser claims a checkable form, which most hook guards in this category lack.
- One file, standard library only, no account and no cloud for enforcement; the receipt chain and the Strata log stay local.

## Cautions

- One maintainer, no independent audit, and an AGPL-3.0 license some shops cannot ship.
- It cannot see around hooks: a tool call that bypasses the hook surface is invisible to the gate, which the project says plainly.
- Parse failures fail open, so a hostile payload that defeats the parser is allowed, and the deterministic rule set stops a fixed list of command patterns rather than reasoning about intent.
- The paid Operator tier is a closed binary delivered from Payhip, and the Payhip page refuses fetchers, so the price and the upgrade terms are verifiable only through the README and changelog.
- The memory-layer history still dominates the project's discoverability (the npm package is `vestige-mcp-server`), so documentation about the gate and documentation about the memory server are easy to conflate.

## Pricing

Operator Lite is free and open source under AGPL-3.0, no account.
Vestige Operator is $149 once, with every later version included and a 30-day refund, delivered as a downloadable archive.
The memory server is part of the free AGPL-3.0 build.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-17 | Operator | Recorded at $149 one-time, every later version included | https://github.com/samvallad33/vestige |

## Compared to

- [CC Safety Net](../cc-safety-net/index.md): the widest free parse-then-decide guard, MIT, sixteen agent CLIs, no paid tier and no receipts; choose CC Safety Net for breadth at zero cost, Vestige for shadow-mode replay, receipts, and the causal walk behind the gate.
- [HOL Guard](../hol-guard/index.md): approvals, supply-chain inspection, org policy on Guard Cloud, and a published coverage contract; choose HOL Guard when team policy and per-harness coverage assertions matter, Vestige for a single-file personal gate with a one-time purchase instead of a subscription.
- [Veto](../veto/index.md): an authorization kernel you wrap tools with in code, with approval routing and portable receipts; choose Veto for in-process gates on money-and-data actions across frameworks, Vestige for hook-level defense of one developer machine.

## Bottom line

**Recommended for Claude Code and OpenClaw users who want a shadow-first local firewall with receipts, a replayable history of near-misses, and a one-time paid upgrade instead of a subscription.**
Not for org-scale governance (that is a control plane, not a workstation gate), not for anyone who needs an independent security review first, and not where fail-open parsing is an unacceptable failure mode.

## Changes

- 2026-10-17 - Created from the memory routing resolution, profiling the fail-closed Operator gate and the Strata receipt log after the pivot from queryless memory, with the changelog pivot timeline as the critical angle.
- 2026-10-19 - Release train moved to v5.0.0 (2026-10-18), the PRECEDENT release: a read-only `precedent` tool over the gate's stop receipts, a `gather` issue hunt, a WebGPU dashboard rebuild, and two maintainer-found hook security fixes (a command-injection path in a hook script and hooks running Python without isolated mode).
- 2026-10-25 - Release train moved to v5.0.1 (2026-10-23): Retroactive Salience Backfill returns to the Strata memory path, so new information can raise or lower the salience of earlier memories.
- 2026-10-30 - Release train moved to v6.0.0 (2026-10-28): the Reflex tool carries every hook firing into the server, where gate receipts become stop memories and every firing lands in a hash-chained Hook Ledger under a context manifest with failure pairing, stale-belief push, and compaction survival, and Operator Lite absorbs every per-call rule the paid gate had (42 rules, 27 STOP and 15 SHADOW, planted canaries included), leaving Operator to sell laws, the Board, the weekly Letter, onboarding, and the cross-session stop record.
- 2026-11-05 - Release train moved to v6.2.0 (2026-11-03, no v6.1.0 tag published): the public MCP surface fixed at six tools (session, remember, recall, causal_walk, curate, precedent), with typed-id recall resolution, a typed-entity session hook, and suppress demoted to a curate action; the counters refreshed (115 open issues and pull requests, pushed 2026-11-03).
- 2026-11-11 - Release train moved to v6.2.1 (2026-11-10): the Total-Recall deterministic retrieval engine lands in vestige-core, written in Rust under blind execution and wired to the memory server's recall and search_unified surfaces; the counters refreshed (186 open issues and pull requests, pushed 2026-11-11).
- 2026-11-14 - Release train moved to v6.2.2 (2026-11-12): the Forensic-8 zero-vector recall engine, which runs recall with zero embeddings, zero vectors, and zero cloud model calls while keeping exact handles exact and causal edges backward-only, with self-measured recall figures published on RULER QA1/QA2, LoCoMo-10, and LongMemEval-S; the counters refreshed (234 open issues and pull requests, pushed 2026-11-14).
- 2026-11-18 - The open-issue and pull-request count collapsed from 235 to 9 because the maintainer closed its own wave-tracking issues in bulk (2026-11-18, issues numbered in the 600s and 700s), a housekeeping move recorded so the swing is not read as community activity; no new release past v6.2.2 (2026-11-12) with the default branch pushed 2026-11-18.
- 2026-11-20 - No release past v6.2.2; the default branch pushed 2026-11-19 on strata-import wave labeling only; the counters holding (9 open issues and pull requests).
- 2026-11-22 - Release train moved to v6.2.3 (published 2026-11-20, "SOTA zero-vector causal memory and safety kernel", published without release notes); the default branch's latest commit moved to 2026-11-20 on a README restructure, and the counters fell to 0 open issues and pull requests with the maintainer's README cleanup.
- 2026-11-25 - Rotation re-verification: every cited URL re-fetched and live (the repo, releases, and release-tag pages, the changelog with an Unreleased section on MCP wire compatibility, the Operator Lite README, and the HN search and Show HN thread); no release past v6.2.3 with the default branch pushed 2026-11-24 on retrieval work; the counters refreshed (3 open issues and pull requests).
- 2026-11-27 - Release train moved to v7.0.0 (2026-11-25), a major: fail-closed mid-session execution leases on the PreToolUse and PostToolBatch hooks, five zero-cloud GitHub PR bots (causal gate, Unicode and secret shield, ablator, bisector, hygiene) with native SARIF 2.1.0 output, the vestige card, shield, and pr-audit commands, the MCP inputSchema compatibility fix that drops root-level oneOf, anyOf, and allOf (the changelog's Unreleased item last run), and recall moved to exact-token BM25 with embeddings gone; the bulk of the release is the zero-vector causal retrieval engine with self-measured benchmark tables, so the category-fit watch stays open as the gate gains surface while the retrieval work grows; the What it is section gains the v7.0.0 enforcement line and the stale releases reference is corrected from v6.0.0; the counters refreshed (0 open issues and pull requests, default branch 2026-11-26).
- 2026-12-01 - v7.1.0 (2026-11-29) replaced the per-call Python hook subprocesses with the standalone `vestige-hook` native Rust binary across all 24 host hook integrations (hook preflight and `memory_hook` latency cut 3.6 to 19.3 times per the changelog), the README was rewritten as a memory-server page with the firewall framing gone, and the operator-lite README that carried the 42-rule table and the replay command was removed from the default branch, so the gate description now follows docs/REFERENCE.md (Operator Lite 0.3.10 with 30 rules, the 102-rule Operator gate) and the vestige-init README; the dead citation replaced, the releases reference moved to v7.1.0, and the default branch's latest commit now 2026-11-30.
- 2026-12-03 - No release past v7.1.0; the default branch pushed 2026-12-03 with the registry manifests, GitHub Marketplace action descriptions, README copy, and llms.txt updated for the v7 line; the counters refreshed (4 open issues as of 2026-12-03).
- 2026-12-09 - v7.2.0 (2026-12-09) lands mandatory DecisionWhy with offline counterfactual blocking of previously rejected alternatives, closes nine audit bypasses, wires SubagentStop quarantine across the runtime adapters, and ships zero-nudge hard gates beside an optional SEED guard provider; enforcement surface grows again, the seat stays with the fit watch open, and the counters refreshed (27 open issues, pushed 2026-12-09).
- 2026-12-10 - v7.2.1 (2026-12-10) hardens the four gates against embedded quote and backslash breakouts and invisible-Unicode smuggling and fixes Strata checkpoint crash recovery; the counters refreshed (27 open issues, no open pull requests, pushed 2026-12-10).
- 2026-12-16 - Volatile refresh: the 2026-12-15 commits implemented V9 through V13 deterministic cognitive governors with CognitiveKernel wiring beside a four-agent security, crypto, cognitive, and CI audit remediation for v7.2.1, and the 2026-12-16 merge (#951) fixed preinvocation recall with lexical overlap required on topic queries so date-only matches cannot hijack it, a stem prefilter past the 256-node cliff, repository isolation, and an abstention floor, after the v7.2.1 CI and supply-chain fixes (#949); the maintainer mass-closed the queue again (2 open issues and 1 open pull request as of 2026-12-16), and the default branch's newest commit moved to 2026-12-16.
- 2026-12-17 - Full rotation re-verification: every cited URL re-fetched and live (docs/REFERENCE.md re-read with the Operator Lite 0.3.10 thirty-rule and 102-rule Operator gate descriptions unchanged, the vestige-init README's --guard and 102-rule text unchanged, the changelog holding v7.2.1 under an empty Unreleased section, the v5.0.0 and v6.0.0 release pages, the repo and releases APIs read through `gh`, and the HN search answering 200 with the pre-pivot Show HN still the only relevant hit while the item page itself 419s scripted fetches); no release past v7.2.1 with the default branch's newest commit the 2026-12-16 nervous-system cutover merge (#952, the blueprint's sections 1 through 6, protected fences and security contracts preserved); the counters refreshed (2 open issues, no open pull requests).
- 2026-12-19 - The vestige-init package and its README left the default branch in the post-v7.2.1 cleanup, so the `--guard` citation was re-pointed at the README's and the reference's Operator gate line (`vestige init --guard` installing Operator 6.2.1's 102 STOP rules when no gate file exists, the pinned Operator Lite core beside it, an existing gate left as it is); the counters refreshed (6 open issues, 1 open pull request), and the default branch's newest commits the 2026-12-18 referee-lock and Tier-0/Tier-1 hardening pair.

## See also

- [CC Safety Net](../cc-safety-net/index.md) - the free multi-CLI command guard this sits next to on the same hook surface
- [HOL Guard](../hol-guard/index.md) - the freemium guard with the published coverage contract and org cloud
- [Veto](../veto/index.md) - the in-code authorization kernel with the same receipts idea
- [Control Planes Feature Matrix](../control-planes-feature-matrix/index.md) - the category comparison this note joins
- [AgentMemory](../../memory/agentmemory/index.md) - the memory shelf this project pivoted away from, and what its Strata log would have competed with
- [An Agent Is Only as Safe as Its Worst Tool Call](../../../an-agent-is-only-as-safe-as-its-worst-tool-call/index.md) - the corpus argument for gating the call

## References

- https://github.com/samvallad33/vestige - README, rewritten as a memory-server page by v7.1.0 (the one-command `npx @vestige/init` install, the recall and anti-spiral pitch, the six tools, the v7.1.0 benchmark table, AGPL-3.0); the firewall framing of 2026-11-27 is gone and the feature list again carries the Operator gate line (`vestige init --guard` installing Operator 6.2.1's 102 STOP rules when no gate file exists, the pinned Operator Lite core beside it)
- https://api.github.com/repos/samvallad33/vestige - stars, forks, issues, creation and push dates as of 2026-10-17
- https://api.github.com/repos/samvallad33/vestige/releases - release metadata, v7.1.0 (2026-11-29) the latest tagged release after v7.0.0 (2026-11-25)
- https://github.com/samvallad33/vestige/releases/tag/v6.0.0 - the Reflex release notes: the Hook Ledger, stop memories, the context manifest, and the per-call rules moving into the free gate
- https://github.com/samvallad33/vestige/releases/tag/v5.0.0 - the PRECEDENT release notes: precedent tool, gather, dashboard rebuild, hook security fixes
- https://raw.githubusercontent.com/samvallad33/vestige/main/CHANGELOG.md - the pivot timeline (memory to Strata to Operator Lite), the $149 Operator pricing change, and the project's own fixed-vulnerability history
- https://raw.githubusercontent.com/samvallad33/vestige/main/docs/REFERENCE.md - the gate's current description: Operator Lite 0.3.10 with 30 rules and its parser claims, the 102-rule Operator gate, and the tested end-to-end loop, with the feature list also carrying the gate install line (`vestige init --guard` installing Operator 6.2.1's 102 STOP rules only when no gate file exists, the pinned Operator Lite core beside it, an existing gate left as it is); it replaces the operator-lite README removed from the default branch (the 42-rule table, replay command, and platforms text that page carried were last read 2026-11-27) and the vestige-init README removed with its package directory (the `--guard` flag, `operator-gate.py`, and the pinned `lite_core.py` that page carried were last read 2026-12-17)
- https://hn.algolia.com/api/v1/search?query=vestige&tags=story - the community-footprint check as of 2026-10-17
- https://news.ycombinator.com/item?id=48993285 - the 4-point, three-comment Show HN for the pre-pivot memory layer, the thin-footprint signal
