---
title: Tracekit
created: 2026-10-21
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, control-planes, policy-enforcement, receipts, audit, open-source, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers whose agents act on systems that matter and who need a record of what the agent did that survives the agent editing its own logs, with a gate that stops the worst calls before they run.
  Assumes you know what Certificate Transparency is and why ordinary tracing cannot answer for a log the agent can rewrite.
---

Tracekit (Cygnux-Labs/Tracekit) is an MIT signer and evidence log that decides each agent tool call before it runs (allow, deny, or ask a person), signs every call, decision, and result into an RFC 6962 Merkle log, and exports each run as a .tkb bundle that independent Python and TypeScript verifiers check offline.

**Its design point is borrowed from Certificate Transparency: the agent never holds a signing key and never numbers the records, so whether the log can be trusted stops depending on the agent's own report and starts depending on where the signer runs and who witnesses it.**

## What it is

Three pieces: an SDK or hook inside the agent (Python and TypeScript, with quickstarts for Claude Code, Codex CLI, Cursor, Gemini CLI, the OpenAI Agents SDK, LangChain, MCP, CrewAI, and about twenty-five integrations in all), a signer process placed out of the agent's reach, and the log.
The signer answers allow, deny, or ask for each call, signs the call, the decision, and the result as Ed25519 over RFC 8785 canonical JSON, and chains each record to the hash of the one before it, so a changed byte fails verification at that record.
Checkpoints are C2SP signed notes that independent witnesses cosign, and `tracekit export` produces one .tkb file per run that `tracekit verify` checks offline against pinned keys, answering VERIFIED, FAILED, or UNVERIFIABLE and naming the record that changed.
The signer-placement table is the threat model in miniature: laptop dev mode runs where the agent's own user can reach the key and records that fact, while separate-user, container, and central-HTTPS modes record stronger isolation.
v1.5.0 (2026-10-28) adds the first cross-agent surfaces, all experimental: an A2A gateway with C2C transfer records, PCM 0.1 proof-carrying messages between agents, and tracekit graph, a graded graph of what agents did across runs, plus coding-agent hooks for goose, Qwen Code, Antigravity CLI, and Factory Droid beside the Claude Code, Codex, Cursor, Gemini CLI, and OpenCode wiring.
The project is ten weeks old at this read (repository created 2026-09-26) from Cygnux Labs, which offers a free two-week pilot, the docs live in the repository wiki, and the team posted its own arXiv paper (2609.35659, revised 2026-10-21) describing the design and the experiments.

## Status

Active and very young: 138 stars and 9 forks as of 2026-10-28, with 109 open issues and pull requests (87 issues and 22 pull requests by the search API) as of 2027-01-01 (115 with 86 issues and 29 pull requests on 2026-12-27) and the default branch's newest commit on 2026-12-30 (the PR-comment rule keeping an author's summary as it is only when its first line is the proof's own lead, #1470, after the 2026-12-11 postmortem account of a run that ended without finishing, after the workspace-head recording extended to Codex, Cursor, Gemini CLI, OpenCode, Kilo Code, and Copilot CLI, the yamlmini boolean reading, #1433, plain words replacing jargon in the run review's cross-check, reasoning, and unchecked-lines views, #1279, the graded proof card for a pull request that the reviewer's CI verifies on its own, #1355, and the 2026-12-04 TypeScript verify about six times faster on large bundles, #1298), created 2026-09-26, with v1.8.2 (2026-12-03, PyPI in step) the latest release after v1.8.1 (2026-11-28) and v1.8.0 (2026-11-27) and notice, cost, proof, and experimental OpenClaw work landing on the default branch after them.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Cygnux-Labs/Tracekit&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Cygnux-Labs/Tracekit&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Cygnux-Labs/Tracekit&type=date&legend=top-left" />
</picture>

**The README's own boundary table is the critical read: a verified run proves the record is intact, not that every action was captured, and the log catches tail truncation and re-signing with a stolen key only when a witness holds a copy of the head, but the witness and the monitor are both experimental and no public witness is running yet.**
The proof numbers (1,191 of 1,191 harmful calls stopped across 11 classes with one false alarm in 1,066 as read 2026-12-03, up from 699 of 699 at the first read, 0.91 milliseconds added per call at p99, 8 of 8 tamper attacks caught with a witness) are all self-reported, and the project's own paper concedes the sharper number: on calls written blind to the rules, the policy packs stopped or held only 211 of 420, so the paper itself calls the rules a tripwire and the signer's isolation the real boundary.
A Hacker News search re-run 2026-12-03 returns no threads about this project; the hits are an unrelated 2011 JavaScript stack-trace library and a different repository with the same name, so the community footprint is the repository alone.

## Strengths

- The trust model is stated in deployment terms rather than adjectives: the placement table names who can reach the keys and what isolation each mode records, and unwitnessed runs verify as dev.
- Gating and evidence are one artifact: the deny that stopped the call and the signed record that proves it land in the same log, which neither a tracer nor a bolt-on audit layer gives you.
- The standards stack (Ed25519, RFC 8785 canonical JSON, RFC 6962 Merkle trees, C2SP checkpoints) is checkable rather than proprietary, and the verifiers are separate implementations in two languages.
- The demo shows the exact failure the tool exists to catch: a scripted agent deletes orders, rewrites its own log, and verification fails at the tampered record.

## Cautions

- Ten weeks old, zero community footprint, and every security number is the project's own; nobody independent has tried to break the log.
- Without a witness, the two attacks that matter most (truncating the tail, re-signing with a stolen key) are exactly the ones the log cannot catch, and no public witness exists yet.
- Placement decides everything: the laptop dev mode records `same-user` isolation, which the README itself says a knowing agent could exploit by reading the key and re-signing.
- The name collides with an older JavaScript library and at least one other agent project, so searching for coverage takes care.

## Pricing

Free and open source under MIT, self-hosted, no account.
The vendor sells a free two-week pilot for teams whose agents act on systems an outsider audits; no dollar prices are published anywhere cited, so there is nothing to track.

## Compared to

- [Veto](../veto/index.md): both decide calls before they run with offline-verifiable receipts, but Veto evaluates your YAML rules inside your process, while Tracekit separates the signer from the agent so the agent cannot touch the record; choose Veto for an in-process gate, Tracekit when the record has to survive the agent.
- [arifOS](../arifos/index.md): the kernel that judges proposals against thirteen policy floors and publishes its own self-audit; choose arifOS for verdict governance, Tracekit when the tamper-evident record itself is the product.
- [Vestige](../vestige/index.md): the single-file hook gate with hash-chained receipts defending one workstation; choose Vestige for personal defense, Tracekit when an auditor, customer, or insurer must trust the record.

## Bottom line

**Recommended as the category's first Certificate-Transparency-style evidence plane, worth piloting where an agent's actions need a record a third party can trust, with the caveat that the witness tier the trust argument depends on does not exist publicly yet.**
Not for anyone who needs an independently reviewed gate today, and not for debugging a prototype, where the README itself points you to OpenTelemetry, Langfuse, or LangSmith.

## Changes

- 2026-10-21 - Created from the awesome-ai-governance scan (added to the source's Agent Action Records section on 2026-10-19), profiling the CT-style signer as the category's first witness-cosigned evidence log.
- 2026-10-25 - Release train moved to v1.4.2 (2026-10-24, PyPI in step), the sixth release in nine days, and the open-issue count rose from 12 to 22.
- 2026-10-30 - Release train moved to v1.5.0 (2026-10-28): experimental cross-agent surfaces (an A2A gateway with C2C transfer records, PCM 0.1 proof-carrying messages, and tracekit graph), policy packs for database-client destructive statements and repository deletion, coding-agent hooks for goose, Qwen Code, Antigravity CLI, and Factory Droid, and the README proof line moved to 699 of 699 harmful calls; added the project's arXiv paper, which states the blind-pool tripwire result (211 of 420) itself.
- 2026-11-01 - Release train moved through v1.5.1 (2026-10-30) to v1.5.2 (2026-10-31, PyPI in step), both point releases without release notes; the counters refreshed (30 open issues and pull requests, pushed 2026-11-01).
- 2026-11-05 - Release train moved to v1.5.3 (2026-11-03, PyPI in step), another point release without notes; the counters refreshed (57 open issues and pull requests, pushed 2026-11-05).
- 2026-11-11 - Release train moved to v1.6.0 (2026-11-09, PyPI in step), another release without notes; the counters refreshed (72 open issues and pull requests, pushed 2026-11-11).
- 2026-11-18 - Full rotation re-verification: every cited URL re-fetched and live (the README, the repository and releases APIs, PyPI, the arXiv paper, the witnesses wiki, the awesome-ai-governance source, and the HN search still returning only the unrelated 2011 JavaScript library and a same-named 2026 tool), the release train moved to v1.7.2 (2026-11-18, PyPI in step the same day) with the intermediate v1.7.x tags shipping without release notes, and the counters refreshed (66 open issues and pull requests, pushed 2026-11-18).
- 2026-11-20 - No release past v1.7.2; the default branch pushed 2026-11-20 with unreleased TypeScript executor helpers for the Claude Agent SDK and a LangGraph gate warning when the signer lacks call state or claim; the counters refreshed (121 open issues and pull requests).
- 2026-11-22 - No release past v1.7.2 with PyPI holding; the default branch pushed 2026-11-22 with unreleased reviewer work persisting answered approval ids so a restart does not re-suggest; the counters refreshed (107 open issues and pull requests).
- 2026-11-25 - Release train moved to v1.7.3 (2026-11-24, PyPI in step the same day, no release notes); the default branch pushed 2026-11-25 with unreleased signer work signing a subagent's calls with its agent_id on both hooks, Strands Agents 1.66 marked tested, and Browser Use 1.x reading the calls a cell or delivery names; the counters refreshed (84 open issues and pull requests).
- 2026-11-27 - v1.8.0 tagged on the default branch (2026-11-27) with its release page pending and PyPI holding at 1.7.3, carrying CI-runner and Python 3.9 test fixes for 1.8's new tests and eval re-records over the release, with eval corpus cases for the approval-answering deny (TK-D012, #1170) landing after it; the counters refreshed (60 open issues and pull requests, pushed 2026-11-27).
- 2026-12-01 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com URLs read through the authenticated API after the anonymous check hit its hourly quota), v1.8.1 (2026-11-28) confirmed on the releases page with PyPI at 1.8.1 in step, the post-1.8.1 default-branch commits (the signer-package lockfile, timed asserts scaling by machine scale) still without a release; the counters refreshed (77 open issues and pull requests, pushed 2026-12-01).
- 2026-12-03 - Full rotation re-verification: every cited URL re-fetched and live (the README's proof line, now 1,191 of 1,191 harmful calls stopped with one false alarm in 1,066 where the first read had 699 of 699, and its placement table, the witnesses wiki still marked experimental, the arXiv paper, PyPI, the api.github.com URLs read through the authenticated API, and the HN search still returning only the unrelated 2011 JavaScript library and the same-named 2026 tool), v1.8.1 (2026-11-28) confirmed on the releases page with PyPI at 1.8.1 in step, and the post-1.8.1 default-branch commits unreleased (notices by Discord and email, tracekit cost by agent or person, a tracekit proof summary for a pull request, experimental OpenClaw support, a resident hook helper at about 60 ms a call, and recording while the signer is down, 2026-11-29 to 2026-12-03); the counters refreshed (68 open issues and pull requests, main's newest commit 2026-12-03), and the stale five-weeks-old age in What it is and Cautions corrected to ten weeks.
- 2026-12-07 - No release past v1.8.2; the default branch pushed 2026-12-07 with a graded proof card for a pull request that the reviewer's CI verifies on its own (#1355) and the open counters moved to 87 issues and pull requests, 70 of them issues.
- 2026-12-11 - No release past v1.8.2; the default branch pushed 2026-12-11 with a postmortem account of a run that ended without finishing and the workspace-head recording extended to Codex, Cursor, Gemini CLI, OpenCode, Kilo Code, and Copilot CLI; the counters refreshed (99 open issues and pull requests, 86 of them issues), and the README proof line re-read unchanged at 1,191 of 1,191 harmful calls stopped with one false alarm in 1,066.
- 2026-12-14 - Rotation re-verification: every cited URL re-fetched and live (the repository, releases, and PyPI APIs, the docs wiki, the arXiv paper, and the HN search); v1.8.2 (2026-12-03) still the latest release with tracekit-ai verified in step at 1.8.2 on PyPI and the default branch's newest commit on 2026-12-11, the README proof figures re-read unchanged (1,191 of 1,191 harmful calls stopped with one false alarm in 1,066, 8 of 8 tamper attacks caught); the counters refreshed (86 open issues and 16 open pull requests as of 2026-12-14); no drift beyond the counters.
- 2026-12-22 - Full rotation re-verification: every cited URL re-fetched and live (the repository, releases, and PyPI APIs read through the authenticated API, the docs wiki, the arXiv paper, the awesome-ai-governance source, and the HN search still returning only the name-colliding JavaScript library); v1.8.2 (2026-12-03) still the latest release with tracekit-ai verified in step at 1.8.2 on PyPI and the default branch's newest commit holding at 2026-12-11, the README proof figures re-read unchanged (1,191 of 1,191 harmful calls stopped with one false alarm in 1,066, 8 of 8 tamper attacks caught with a witness), the placement table's same-user dev-mode row and the witnesses wiki's experimental status confirmed; the counters refreshed (86 open issues and 21 open pull requests as of 2026-12-22); no drift beyond the counters.
- 2026-12-27 - Full rotation re-verification: every cited URL re-fetched and live (the repository, releases, and PyPI APIs read through the authenticated API, the README's proof figures and placement table re-read, the witnesses wiki still experimental with its Rekor anchor off unless TRACEKIT_ENABLE_REKOR=1, the arXiv paper, and the HN search returning only the name-colliding JavaScript library and the same-named 2026 cost tool); v1.8.2 (2026-12-03) still the latest release with tracekit-ai verified in step at 1.8.2 on PyPI and the default branch's newest commit holding at 2026-12-11, the README proof figures re-read unchanged (1,191 of 1,191 harmful calls stopped with one false alarm in 1,066); the counters refreshed by type (86 open issues and 29 open pull requests as of 2026-12-27); no drift beyond the counters.
- 2027-01-01 - Volatile refresh: the default branch moved to the PR-comment rule keeping an author's summary only when its first line is the proof's own lead (#1470); the counters refreshed by type (87 open issues and 22 open pull requests as of 2027-01-01).

## See also

- [Control Planes Feature Matrix](../control-planes-feature-matrix/index.md) - the category comparison this note joins
- [Veto](../veto/index.md) - the in-process receipt gate this contrasts with on signer placement
- [arifOS](../arifos/index.md) - the other evidence-first kernel, with its self-audit as the critical angle
- [An Agent Is Only as Safe as Its Worst Tool Call](../../../an-agent-is-only-as-safe-as-its-worst-tool-call/index.md) - the corpus argument for judging the call before it runs

## References

- https://github.com/Cygnux-Labs/Tracekit - README: design, signer-placement table, boundary table, standards, proof tables
- https://api.github.com/repos/Cygnux-Labs/Tracekit - stars, forks, issues, creation and push dates as of 2026-10-21
- https://api.github.com/repos/Cygnux-Labs/Tracekit/releases - v1.5.0 (2026-10-28) and the release train
- https://pypi.org/pypi/tracekit-ai/json - tracekit-ai 1.8.2, the SDK package in step with the v1.8.2 release
- https://arxiv.org/abs/2609.35659 - the project's own paper: the design, the 21 experiments, and the blind-pool tripwire concession
- https://github.com/Cygnux-Labs/Tracekit/wiki/Witnesses - checkpoint mechanics, the per-witness trust model, and the experimental status
- https://github.com/agentrust-io/awesome-ai-governance - the listing that surfaced it (Agent Action Records, added 2026-10-19)
- https://hn.algolia.com/api/v1/search?query=tracekit&tags=story - the zero-thread footprint check and the name collisions
