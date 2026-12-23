---
title: arifOS
created: 2026-10-16
updated: 2026-12-23
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, control-planes, policy-enforcement, governance-kernel, mcp, open-source, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers who want a deterministic judge between an agent's proposal and its execution, and who will read a self-audit before trusting a governance kernel.
  Assumes you know what an MCP tool call and a hash chain are.
---

arifOS (ariffazil/arifOS) is an AGPL-3.0 governance kernel for MCP agents that evaluates a proposed action against thirteen constitutional floors before it executes, returns one of seven verdicts (SEAL, HOLD, SABAR, PARTIAL, PROVISIONAL, HOLD_888, VOID), and writes each verdict to an append-only hash-chained ledger called VAULT999.

**Its separation of powers is the design point: proposer, judge, executor, and witness are four different components (the sibling projects A-FORGE, FRAME, and the AAA plane), and the judge never consults a model, so the same proposal always yields the same verdict.**

## What it is

A single-maintainer kernel you self-host or reach as the maintainer's public MCP endpoint (streamable HTTP, eight canonical verbs, published schemas), installable with `pip install arifos` and calendar-versioned (PyPI 1!2026.12.8).
The federation assigns roles so no component holds all the power: AAA does discovery and attention, arifOS judges, A-FORGE executes (file, service, and git mutations gated by per-action-class budgets, HMAC-signed requests, and a receipt per run), FRAME witnesses, and VAULT999 remembers, with proposer-judge-executor-witness separation stated as an invariant.
The thirteen floors are the policy gates, the pinned independent audit naming F2, F11, F12, and F13 as the ones failing, and the wire contract answers with seven verdicts rather than a boolean.
Since 2026-10-30 the kernel's init envelopes also carry a model-governance card naming the model provenance of each response, minted server-side only and answering UNKNOWN fail-closed when absent, which took the enforcement surface from 32 to 33.
Verdicts land in VAULT999 (457,000-plus append-only records per the repository's own manifest) with decision context, evidence references, and provenance hashes, and an A2A v1.0 agent card exposes the kernel to agent-to-agent discovery.
The maintainer positions it as the layer between "agent wants to act" and "action is permitted", explicitly not a model, not an agent framework, and not a sandbox.

## Status

Active and early: 54 stars and 9 forks as of 2026-10-18, with 25 open issues and pull requests (8 issues and 17 pull requests by the search API) as of 2026-12-23, the default branch's newest commit the 2026-12-15 webencodings dependency bump (#1101) behind the VAULT999 reader probing the real vault homes and failing closed (#1148) and the CI hygiene gates (a tracked-but-ignored gate with an expiry ledger and class-B ratchet, #1149, per-repository class_a_extra declarations, #1150, and 24 published non-source files untracked, #1147), with the 2026-12-17, 2026-12-20, and 2026-12-22 repository pushes landing off main, after the 2026-12-14 push landing federation zen (VISION_ORGAN declared a federated capability package with placement declaration, an evidence bridge, and a red-capable gate, #1142) beside the constitutional reality closure on vault999, phoenix, and hibernation (#1141) and the FI-009 verify fixes (/999/verify over the full population, a memory warrant, and HIB verdict carry), after the 2026-12-13 push closing the F6 authority-binding floor's issuance side (durable storage, consent enforcement, and a verify endpoint, #1086), beside the CI core-tests baseline ratchet (#1085) and the F1-F13 reality-integrity fixes (#1084), after the 2026-12-12 push landing the README's 9-tool wire count (the canonical 8 verbs plus the declared coordination tool, re-checked 2026-12-13 in the README's own line) beside the #1071 audit-zen merge and a uv 0.7.22 lock regeneration, after the 2026-12-11 tools_sot.yaml regeneration landing arif_init challenge mode and the 2026-12-09 single public tool list, 8 canonical tools plus the arif_report ancillary, behind a CI parity gate, created 2025-11-17, with the public kernel endpoint answering healthy when I checked on 2026-10-16.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ariffazil/arifOS&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ariffazil/arifOS&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ariffazil/arifOS&type=date&legend=top-left" />
</picture>

**The most striking artifact is the README's own verified-state block, machine-stamped by the project's probe scripts and reading like an adversarial audit the project ran on itself: the current self-measurement (re-fetched 2026-12-20 with the block still stamped @2026-12-13T01:33:26Z at release arifos-44b4dc3 with the same conclusions as the 2026-11-22T23:43Z reading of 2026-12-07, clearing the @2026-11-21T06:06:38Z stamp the 2026-12-10 read held) reads the kernel degraded with 12 of 13 floors measured pass and no floor named failing, vault999 stale, and the deployed build's drift flag reading aligned (source, build, and deployment on one commit), against the pinned independent audit of 2026-10-11 still reading 2 pass, 4 fail (F2, F11, F12, F13), and 7 unmeasured, and the block itself warns that these are two different witness objects, with verified actor identity, receipt fidelity on the invocation-telemetry surface, and independent reconstruction all still failing in the audit line.**
That same block admits an earlier 13-of-13 floors reading was a false pass caused by a threshold defect, and states plainly that there are no customers, no pilots, no independent benchmark, no external security audit, and zero revenue.
**The 2026-11-29 README section that measured the one link the floors do not cover and found it near zero (6,735 governed events, only 20 carrying a consequence measurement, 183,763 receipts carrying 52,576 consequence payloads, none a governance event, the README's own governance-theatre verdict) was reworked off the README by the 2026-12-09 commit, its figures last read in full 2026-12-07; the successor is a 2026-12-08 Consequence inheritance section where arif_judge records counterfactual pairs with a derived decision_effect taxonomy on a hash-chained ledger, and it concedes the loop stays BUILT_UNPROVEN until one sealed pair carries two resolvable receipts and an independent outcome witness; a restructure landed by the 2026-12-11 re-fetch (the branch policy names a 2026-12-10 housekeeping run and a pre-zen-20261210 tag) and the Consequence inheritance section is gone from the README, its figures keeping their 2026-12-07 full read, with the README's standing What is not yet proven section re-read 2026-12-14 carrying the same concessions compacted under an Unmeasured is not pass line with their sources pointed at CURRENT_VERIFIED_STATE.md and CLAIM_REGISTRY.yaml (no external verifier bound, unsigned actor binding, receipt fidelity HOLD persisted as ok:true, one event omitted from organ counters), beside an Honest state badge row in the README header.**
A Hacker News search returns no threads about arifOS, so an eleven-month-old kernel has zero community footprint, and the awesome-ai-governance directory listing (added 2026-10-16) is the only third-party surface I found.

## Strengths

- The separation of powers is checkable architecture, not a promise: a judge that cannot execute, an executor that cannot self-authorize, and a witness on separate infrastructure are properties you can test.
- The judge is deterministic and model-free, so policy cannot drift with a model update and the verdict is reproducible from the proposal alone.
- The self-audit culture is unlike anything else in this category: the project publishes its own failing floors, a caught false pass, and a zero-revenue statement, which makes every other claim falsifiable.
- Receipt-first audit: consequential verdicts land in an append-only hash chain with evidence references, and CI gates enforce MCP conformance, vault integrity, and runtime drift.

## Cautions

- The kernel's own audit says actor identity is unverified on the live path (observed calls arrived unsigned) and a HOLD verdict was persisted as ok:true on the telemetry surface, so the receipts are not evidence-grade yet by the project's own reading.
- The independent audit still shows only 2 of 13 floors passing and 7 unmeasured, and the project's own rules are that unmeasured is not pass and that self-measurement is not an independent audit.
- One maintainer, zero community footprint, and AGPL-3.0, which some shops cannot ship.
- The vocabulary is dense and self-referential (floors, organs, federation contracts, verdict names like SABAR and HOLD_888), so evaluation costs more reading time than any other gate in this category, and the solo compose stack runs everything on one host, which the project itself discloses.

## Pricing

Free and open source under AGPL-3.0, self-hosted, with the maintainer's own deployment public on the internet.
No paid tier or price exists anywhere in the project, and the README's own audit records zero revenue, so there is nothing to track.

## Compared to

- [Veto](../veto/index.md): both return pre-execution verdicts with receipts, but Veto evaluates YAML rules over tool calls inside your process, while arifOS is a federation-level kernel with thirteen floors and a model-free judge; choose Veto for an embeddable gate, arifOS for a separation-of-powers kernel.
- [OpenAPPA](../openappa/index.md): information-flow labels over what an agent reads; arifOS judges what an agent proposes to do.
- [IBM ContextForge](../ibm-contextforge/index.md): the adopted MCP gateway layer; ContextForge authenticates and rate-limits traffic at the wire, arifOS judges each proposed action against policy floors before execution.

## Bottom line

**Recommended as the category's clearest separation-of-powers design and a watch-or-fork candidate; the self-audit makes it the easiest kernel here to evaluate, and the same audit is why it is not yet one to deploy.**
Not for anyone who needs verified actor identity, measured floors, or a community to escalate to today.

## Changes

- 2026-10-16 - Created from the awesome-ai-governance scan (PR #148, 2026-10-16), profiling the AGPL-3.0 MCP governance kernel with its own false-pass self-audit as the critical angle, and folding the sibling executor A-FORGE into the note per the sibling fold precedent.
- 2026-10-21 - The README's self-measurement block moved to 7 of 13 floors measured pass with the kernel self-reporting degraded (2026-10-20 stamp), against the unchanged 2026-10-11 independent audit reading of 2 pass, 4 fail, and 7 unmeasured; the status and caution rewritten to keep the two witness objects separate.
- 2026-10-23 - The self-measurement block moved again to 10 of 13 floors measured pass, failing F1 and F8, still self-reporting degraded (2026-10-21 stamp), with the independent audit reading unchanged and the PyPI package trailing at 1!2026.10.17 while repository tags reached v2026.10.23.
- 2026-10-26 - Repository activity claims an F1 fix and new floor measurements ("F1 fixed, F10 measured, F6 unmeasured"), but the README's own drift flag reads repo_live_divergence with deployment pending, so the live self-measurement stamp still reads the 2026-10-21 block (10 of 13 pass, failing F1 and F8) and PyPI still trails at 1!2026.10.17 while tags reached v2026.10.26.
- 2026-10-28 - The self-measurement stamp moved to 2026-10-26 (11 of 13 floors pass, failing F8 only, drift aligned with source, build, and deployment on one commit), clearing the F1 failure the 10-26 drift flag had held undeployed, against the unchanged 2026-10-11 independent audit; PyPI still trails at 1!2026.10.17 while tags reached v2026.10.27.
- 2026-10-30 - The self-measurement stamp moved to 2026-10-29 (12 of 13 floors measured pass, F6 unmeasured, none failing, kernel still degraded, drift aligned), clearing the F8 failure, against the unchanged 2026-10-11 independent audit; the kernel also landed a model-governance card on its init envelopes (server-minted model provenance, fail-closed UNKNOWN, enforcement surface 32 to 33), and PyPI still trails at 1!2026.10.17.
- 2026-11-01 - The self-measurement stamp held at 2026-10-29 (12 of 13 measured pass, F6 unmeasured, drift aligned) and PyPI still trails at 1!2026.10.17, while the README's known-gaps table now records an external researcher security review in progress since 2026-08-25 with findings landed (a fetch-surface SSRF fixed, a Cypher-injection key whitelist, a fastmcp path-traversal containment guard), and the README lists this corpus among its candidate independent references.
- 2026-11-05 - The self-measurement stamp held at 2026-10-29 (12 of 13 measured pass, F6 unmeasured, drift aligned on the deployed build) against the unchanged independent audit, but the README's drift line now reads repo_live_divergence with the repo tree ahead of the deployed build and deploy pending, and PyPI still trails at 1!2026.10.17.
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched and live, every signal fact unchanged (self-measurement still stamped 2026-10-29 at 12 of 13 floors measured pass with F6 unmeasured and none failing, kernel degraded, the drift line still repo_live_divergence with deploy pending, the independent audit line unchanged, PyPI still trailing at 1!2026.10.17, the health endpoint answering ok, the HN search still returning no arifOS thread among its 17 loose hits), and the counters refreshed (20 open issues, default-branch push 2026-11-09).
- 2026-11-14 - The self-measurement stamp moved to 2026-11-14 (10 of 13 floors measured pass, 3 unmeasured, none failing, kernel still degraded, vault999 flagged stale, drift aligned on the deployed build) against the unchanged 2026-10-11 independent audit; PyPI caught up at 1!2026.11.13.post1 (uploaded 2026-11-13) after holding at 1!2026.10.17 for a month, and repository tags reached v2026.11.14; the counters refreshed (6 open issues, pushed 2026-11-14).
- 2026-11-20 - The self-measurement stamp moved to 2026-11-18 (12 of 13 floors measured pass, none failing, kernel still degraded, vault999 healthy again after the 11-14 stale flag, drift aligned) against the unchanged 2026-10-11 independent audit; PyPI caught up at 1!2026.11.18, and the counters refreshed (5 open issues, pushed 2026-11-20).
- 2026-11-22 - The self-measurement stamp moved to 2026-11-22 and regressed to 11 of 13 floors measured pass with F3 and F6 failing and vault999 stale again, the deployed build's drift flag aligned while the repo tree runs ahead with deploy pending, against the unchanged 2026-10-11 independent audit; PyPI trails again at 1!2026.11.18 while the default branch carries the 2026-11-22 package-surface alignment work, and the counters refreshed (4 open issues, pushed 2026-11-22).
- 2026-11-25 - The README's generated current-state block was regenerated on 2026-11-22 at 23:43Z, after the 11-of-13 reading recorded above, and reads 12 of 13 floors measured pass with no floor named failing, the kernel still degraded, vault999 stale, and drift aligned with no deploy-pending line, against the unchanged 2026-10-11 independent audit; PyPI holding at 1!2026.11.18; the counters refreshed (10 open issues, pushed 2026-11-24 on a README badge swap).
- 2026-11-29 - Rotation re-verification: every cited URL re-fetched and live, the generated self-measurement block unchanged (stamped 2026-11-22T23:43Z, 12 of 13 floors measured pass, none failing, kernel degraded, vault999 stale, drift aligned) with the source-of-truth lines still reading repo_live_divergence and deploy pending, PyPI holding at 1!2026.11.18, the health endpoint answering ok, and the HN search still returning no arifOS thread among 18 loose hits; the README gained an inheritance-layer section (measured 2026-11-28) reporting that recorded consequences almost never change a later decision (20 of 6,735 governed events carry a measurement, zero governance events), recorded in Status; the counters refreshed (12 open issues, default-branch push 2026-11-29).
- 2026-12-03 - No release past v2026.10.17; the default branch pushed 2026-11-29 and 2026-11-30 with security redactions of third-party identifiers and private detail from the public memory and identity files, then dependency bumps; the counters refreshed (11 open issues as of 2026-12-03).
- 2026-12-07 - No release past v2026.10.17; the default branch pushed 2026-12-07, its newest commit a babel dependency bump (#1052), and the open counters read 14 issues and pull requests, 6 of them issues.
- 2026-12-10 - Volatile refresh with README drift: the 2026-11-29 governance-theatre section (6,735 governed events, 20 carrying consequence measurements, the near-zero link the floors do not cover) was reworked off the README by the 2026-12-09 commit and replaced by a 2026-12-08 Consequence inheritance section recording counterfactual pairs with a derived decision_effect taxonomy that still concedes BUILT_UNPROVEN; the generated self-measurement block now reads a @2026-11-21T06:06:38Z stamp, older than the 2026-11-22T23:43Z reading of 2026-12-07 with the conclusions unchanged; the default branch moved to a 2026-12-09 single-public-tool-list commit; the counters dropped to 2 open issues and 3 open pull requests.
- 2026-12-11 - Volatile refresh with README drift: the Consequence inheritance section is gone from the README by the 2026-12-11 re-fetch (the branch policy names a 2026-12-10 housekeeping run and a pre-zen-20261210 tag), its figures keeping their 2026-12-07 full read, with the What is not yet proven section carrying the unproven concessions and the self-measurement block holding the same @2026-11-21T06:06:38Z stamp; the newest default-branch commit moved to the 2026-12-11 tools_sot.yaml regeneration landing arif_init challenge mode; counters unchanged (2 open issues, 3 open pull requests).
- 2026-12-12 - Volatile refresh with README drift: the README now states a 9-tool wire count (the canonical 8 verbs plus the declared coordination tool, measured 2026-12-12, parsed by the tool-surface parity gate) beside an audit-zen section merge (#1071) and a uv 0.7.22 lock regeneration; the counters moved to 6 open issues and pull requests, 4 of them pull requests.
- 2026-12-13 - Volatile refresh with README drift: the 2026-12-13 push closed the F6 authority-binding floor's issuance side with durable storage, consent enforcement, and a verify endpoint (#1086), beside the CI core-tests baseline ratchet (#1085) and the F1-F13 reality-integrity fixes (#1084); the What is not yet proven section re-read in compact form with its sources pointed at CURRENT_VERIFIED_STATE.md and CLAIM_REGISTRY.yaml and an Honest state badge row added to the README header; the 9-tool wire count re-checked 2026-12-13 in the README's own line; the counters moved to 2 open issues and 2 open pull requests.
- 2026-12-14 - Volatile refresh with README drift: the self-measurement stamp advanced to @2026-12-13T01:33:26Z at release arifos-44b4dc3 reading the same 12 of 13 floors measured pass with kernel degraded, vault999 stale, and drift aligned, clearing the @2026-11-21T06:06:38Z stamp the 2026-12-10 read held; the 2026-12-14 push landed federation zen (VISION_ORGAN declared a federated capability package with placement declaration, an evidence bridge, and a red-capable gate, #1142) beside the constitutional reality closure on vault999, phoenix, and hibernation (#1141) and the FI-009 verify fixes (/999/verify over the full population, a memory warrant, and HIB verdict carry); the counters moved to 6 open issues and 9 open pull requests; the Consequence inheritance section stayed gone and the What is not yet proven section re-read unchanged.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com URLs read through the authenticated API), the generated self-measurement block still stamped @2026-12-13T01:33:26Z with its conclusions unchanged, PyPI moved from 1!2026.11.18 to 1!2026.12.8 (the first package move since 2026-11-18, the What it is figure updated with it), the health endpoint answering ok, the HN search still returning no arifOS thread among 18 loose hits, and the counters refreshed by type (6 open issues and 13 open pull requests as of 2026-12-18) with the repository pushed 2026-12-17 off the default branch.
- 2026-12-23 - Volatile refresh: the counters refreshed by type (8 open issues, 17 open pull requests as of 2026-12-23) with the default branch holding at the 2026-12-15 dependency bump and the repository pushed off it.

## See also

- [Control Planes Feature Matrix](../control-planes-feature-matrix/index.md) - the category comparison this note joins
- [Veto](../veto/index.md) - the embeddable verdict kernel this most closely parallels
- [OpenAPPA](../openappa/index.md) - the information-flow alternative on the data-reading axis
- [An Agent Is Only as Safe as Its Worst Tool Call](../../../an-agent-is-only-as-safe-as-its-worst-tool-call/index.md) - the corpus argument for judging the call before it runs

## References

- https://github.com/ariffazil/arifOS - README: floors, verdicts, federation roles, verified-state block, A2A card, CI gates
- https://github.com/ariffazil/A-FORGE - the sibling executor: per-action-class budgets, HMAC-signed requests, receipt per run, never self-authorizes
- https://pypi.org/pypi/arifos/json - the calendar-versioned PyPI package, 1!2026.10.17
- https://arifos.arif-fazil.com/ - the kernel's documentation and deployment surface
- https://arifos.arif-fazil.com/health - the live endpoint answering healthy as of 2026-10-16
- https://github.com/agentrust-io/awesome-ai-governance - the directory listing that surfaced both repositories (PR #148, 2026-10-16)
- https://hn.algolia.com/api/v1/search?query=arifOS&tags=story - the zero-thread community-footprint check as of 2026-10-16
