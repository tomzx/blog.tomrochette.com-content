---
title: PIC Standard
created: 2026-10-11
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, protocols, agent-security, verification, provenance, open-standard]
readability: 3
audience_notes: >
  Engineers wiring agents to tools that can spend money, export data, or destroy state, who want a
  verification contract at the tool-call boundary, profiled against MCP and the control-plane layer above it.
  Assumes you know what a tool call and a signature keyring are.
---

PIC Standard is an Apache-2.0 protocol for pre-execution action gating: before a high-impact tool call runs, the agent must emit a signed Action Proposal declaring intent, impact, provenance, and evidence, which a local verifier checks fail-closed against a keyring of trusted signers.

**Its bet is that the dangerous moment is the instant before execution, and that guarding it takes a verification contract the agent cannot self-certify, not better system prompts or a policy engine above the harness.**

## What it is

A protocol plus a Python reference implementation (`pip install pic-standard`, `pic-cli verify`), with a TypeScript verifier (`pic-standard-ts`) that passes the same conformance corpus for canonicalization, core, and trust sanitization as of v0.9.1 (2026-10-14).
The contract: a proposal carries intent, an impact class (money, privacy, irreversible, compute), provenance entries with trust levels, claims backed by evidence, and the bound tool call; for high-impact actions at least one claim must cite evidence from trusted provenance or the verifier returns block.
v0.9.1 completed tool binding at the enforcement boundary: the MCP guard and HTTP bridge now bind the sanitized live tool arguments to the verified `action.args` under canonical digest equality, fail-closed, so a call whose arguments diverge from what was verified blocks instead of running.
The evidence model distinguishes hash evidence (integrity only, never a trust upgrade) from signature evidence (authority-bearing through the configured keyring), a rule tightened in v0.8.3 after issue 133.
Specification discipline is unusually formal for the footprint: RFC-0001 as a defensive publication with a SHA-256 anchored artifact, a frozen Canonical JSON v1 spec, PIC-Core and PIC-Evidence drafts in BCP 14 normative language, 93 conformance vectors with an eight-token diagnostic taxonomy, differential CI comparing the Python and TypeScript envelopes, an OpenAPI bridge contract, and signed releases.
The author positions it against identity and delegation work explicitly: PIC decides whether a call is justified to execute now, not who the agent is.

## Status

**Pre-1.0, actively hardened, with the thinnest adoption footprint of any protocol in this category.**
69 stars (2026-10-13), 46 forks (re-read 2026-12-27), and 20 open issues and pull requests, created 2026-01-08, pushed 2026-12-14 at the repository level, that push carrying the default branch's newest commit #214 (the December refund-admission fixtures under the refund-sandbox example, 2026-12-10), with no default-branch commit since, as of 2027-01-01 (GitHub API).
The release train then moved twice in two days: v0.9.2 (2026-12-05) is a security fix for impact binding, where a proposal whose declared impact differs from the class an operator's `impact_by_tool` policy maps its tool to is rejected with PIC_VERIFIER_FAILED before evidence verification, with deployments on 0.3.2 through 0.9.1 told to upgrade (the release names advisory GHSA-r3h7-vqhp-cwwj, which resolves to no public advisory page as of 2026-12-08), and v0.10.0 (2026-12-06) flips secure defaults: an unmapped tool is denied with PIC_POLICY_VIOLATION unless `unmapped_tool_behavior` is set to passthrough, legacy-mode signature evidence is rejected unless `allow_legacy_signatures` is on, policies parse strictly, and the conformance corpus grows from 91 to 93 vectors; 0.10.x is the supported line with no backports to older versions, the protocol identifier stays PIC/1.0 with the Core, Evidence, and Attestation specifications still drafts, and the LangGraph and OpenClaw example demos do not run to their documented outcome (#208, a repair commit for both following on the default branch the same day, #211) (release notes, fetched 2026-12-08).
PyPI shows v0.10.0 (uploaded 2026-12-06); pypistats' trailing-month figure re-read at 559 as of 2027-01-01, up from the 538 the 2026-12-27 re-read returned identical, another rolling-window swing (the corpus rule: read no trend into it; the October window recorded 697) rather than a trend.
The public thread count is one: a Show HN at 1 point (2026-01-13).
Depth signals offset the reach signals: an independent public-material-only stress test of v0.8.3 by HERMETICUM B.C.E. S.r.l. is recorded with its findings adapted into attributed conformance vectors, external contributors landed conformance vectors and Windows CI, and the project publicly calls for co-maintainers.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=pic-standard/pic-standard&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=pic-standard/pic-standard&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=pic-standard/pic-standard&type=date&legend=top-left" />
</picture>

## Strengths

- **The hash-versus-signature evidence rule is the note's best idea**: integrity never upgrades trust, only a keyring signature does, which kills the most likely shortcut in any provenance scheme.
- Fail-closed by construction, with conformance vectors for the falsifiers (hash-only trust upgrades, duplicate IDs, lone surrogates, overpadded signatures) rather than prose assurances.
- The v0.9.0 cross-implementation milestone is the discipline this category's other young specs lack: a second verifier passing the same corpus, with differential CI holding them together.
- Integration guides exist for the stacks agents actually run in: LangGraph, an MCP guard, OpenClaw, and Cordum.

## Cautions

- **Adoption has not started**: 69 stars, a 1-point Show HN, and under a thousand monthly PyPI installs mean no independent deployment record speaks for the protocol.
- v0.9.0 was a breaking release for conformant producers (the semi_trusted trust value now fails validation), and the strict_trust default flipped to secure in the same cycle, so early embedders absorb churn.
- v0.10.0 repeats it with secure defaults (unmapped tools denied, legacy-mode signatures rejected unless opted out) and makes 0.10.x the only supported line, so a 0.9.x deployment upgrades or runs without backports.
- v0.9.1 continued the pattern at the boundary: a proposal-backed call whose live arguments diverge from the verified action.args now blocks (PIC_ARG_BINDING_MISMATCH) where it previously ran.
- One contributor accounts for 141 of roughly 177 commits, the evidence-mode TypeScript parity is still open, and the specs themselves are drafts that become normative only at v1.0.
- The gate only binds callers that opt in; an agent framework that skips the verifier is outside the contract entirely.

## Pricing

Pricing does not apply: the protocol, reference implementation, conformance corpus, and TypeScript verifier are free and Apache-2.0, verified locally with no cloud component.

## Compared to

- [MCP](../mcp/index.md): MCP is the transport that carries the tool call; PIC sits before execution and would block the call MCP would otherwise deliver, and the project ships the MCP guard integration for exactly that seam.
- [Unified Harness Protocol (UHP)](../uhp/index.md): the other young spec in this category built around a conformance suite; UHP standardizes serving harnesses, PIC standardizes refusing tool calls, and both lean on conformance corpora instead of adoption.
- [Cordum](../../control-planes/cordum/index.md): the policy and approval plane above the gate; PIC verifies one proposal's provenance and evidence, Cordum enforces policy across runs, and the integration doc wires one into the other.

## Bottom line

**Recommended for teams building internal agent gateways where a wrong tool call costs money or data, who want a checkable verification contract today and can carry a pre-1.0 dependency.**
Not for teams needing an adopted standard with production references, browser or delegation lanes (A2A territory), or a gate that applies to frameworks that never call the verifier.
My disagreeable claim: this is the protocol layer agent security actually needs, which is why its non-adopter status is a market failure to watch rather than a verdict on the design.

## Changes

- 2026-10-11 - Created after the control-planes resolution routed the protocol here, with the thin-footprint-versus-formal-discipline gap recorded as the critical angle.
- 2026-10-16 - The v0.9.1 release (2026-10-14) landed after the last verification, so the maturity record moved from v0.9.0 to v0.9.1: structured `pic-cli verify --json` output, an optional MCP guard `on_allow` hook, and live-argument binding at the guard and bridge boundary (fail-closed via PIC_ARG_BINDING_MISMATCH), with the conformance corpus grown additively from 84 to 91 vectors and the wire format unchanged; the stale 67-star figure in Cautions was aligned to the recorded 69 baseline.
- 2026-10-22 - Rotation re-verification: every cited URL re-fetched live with no dead sources, the spec train re-confirmed at v0.9.1 with the RFC anchor, the frozen canonicalization spec, and the 91-vector corpus unchanged, PyPI still at 0.9.1 with 697 monthly downloads, and the footprint still the single 1-point Show HN; the repository refreshed (pushed 2026-10-21, 47 forks, 19 open issues).
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart markup (the light-theme source carried the dark-theme parameter; it now points at the default chart, matching the 2026-10-25 fallback fix).
- 2026-10-31 - Re-verification: the spec train re-confirmed at v0.9.1 (PyPI unchanged, 697 monthly downloads standing as its newest window), with the repository pushed 2026-10-28 on a bounded refund sandbox verifier example contributed externally (issue 198) and 20 open issues.
- 2026-11-06 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec train re-confirmed at v0.9.1 with the RFC anchor, the frozen canonicalization spec, and the 91-vector corpus unchanged, PyPI still at 0.9.1 with the 697-download month standing, the footprint still the single 1-point Show HN, the TypeScript verifier repository unchanged (evidence mode still open), and the repository's pushed date moved to 2026-11-02 with no default-branch commits behind it since the recorded 2026-10-28 example, 20 open issues unchanged.
- 2026-11-12 - Re-verification: the spec train re-confirmed at v0.9.1, with the default branch carrying only the 2026-11-06 roadmap revision 2 (docs-only, #199) since the last pass: nine scoped work packages toward v1.0, including the confirmed LangGraph binding gap (the LangGraph PICToolNode does not bind live arguments to the verified action.args), the TypeScript lone-surrogate gap, cross-language numeric boundaries, the native TypeScript evidence slices, canonical-only signing, and the normative spec freeze, with the 91-vector corpus, the 382-test Python suite, and the 149-test TypeScript suite re-counted; the 2026-11-09 pushed_at sits outside the default branch, and open issues refreshed to 22.
- 2026-11-15 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec train re-confirmed at v0.9.1 (release, PyPI, the RFC anchor, the frozen canonicalization spec, and the 91-vector corpus unchanged, the HERMETICUM provenance note and the single 1-point Show HN standing), the TypeScript verifier's evidence-mode parity still open with its newest commit 2026-11-06, forks and open issues refreshed (48 forks, 20 open issues, pushed 2026-11-12), and pypistats' trailing-month figure re-read at 523 as of 2026-11-15, down from the recorded 697, a rolling-window swing read as no trend.
- 2026-11-17 - Re-verification: the 2026-11-16 pushed_at moved by a side-branch push with the default branch quiet since 2026-11-12, whose newest default-branch commit remains the MCP-guard fix separating post-allow tool failures from PIC blocks (#201), unreleased past v0.9.1; the spec train stays at v0.9.1 and nothing else moved.
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec train re-confirmed at v0.9.1 (the release tag, PyPI, the RFC-anchored version table, the HERMETICUM provenance note, and the footprint's single 1-point Show HN all standing), the TypeScript verifier's evidence-mode parity still open (its newest commits 2026-10-10, pushed 2026-11-06), the default branch still quiet since the 2026-11-12 MCP-guard fix with the 2026-11-16 pushed_at a side branch, forks and open issues refreshed (47 forks, 19 open issues), and pypistats' trailing-month figure re-read at 492 as of 2026-11-22, another rolling-window reading taken as no trend.
- 2026-12-03 - Re-verification on the pushed signal: the default branch moved for the first time since the 2026-11-12 MCP-guard fix with one commit on 2026-12-02, a signed-approval light-controller example with a cross-language interop bundle (#204), unreleased past v0.9.1 with the spec train unchanged; forks and open issues refreshed (48 forks, 21 open issues and pull requests)
- 2026-12-08 - Re-verification on the pushed and release signals: two releases in two days, v0.9.2 (2026-12-05, a security fix for impact binding that rejects a proposal whose declared impact differs from its operator-mapped class with PIC_VERIFIER_FAILED, advisory GHSA-r3h7-vqhp-cwwj) and v0.10.0 (2026-12-06, secure defaults that deny unmapped tools and reject legacy-mode signatures unless opted out, policies parsed strictly, the conformance corpus 91 to 93 vectors, 0.10.x the supported line with no backports); PyPI at 0.10.0 and pypistats at 476 for the trailing month as of 2026-12-08, forks and open issues unchanged at 48 and 21
- 2026-12-10 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec train re-confirmed at v0.10.0 (the spec-status table naming it the current Python reference implementation, PyPI unchanged at 0.10.0 uploaded 2026-12-06), pypistats' trailing-month figure re-read at 448 as of 2026-12-10, another rolling-window reading taken as no trend, the TypeScript verifier's evidence-mode parity still open (its newest commit 2026-11-06), the footprint still the single 1-point Show HN, and open issues refreshed to 20
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec train re-confirmed at v0.10.0 (PyPI unchanged at 0.10.0 uploaded 2026-12-06), pypistats' trailing-month figure re-read at 413 as of 2026-12-13, another rolling-window reading taken as no trend, the footprint still the single 1-point Show HN, and the default branch moved to #214, publishing the December refund-admission fixtures under the refund-sandbox example (2026-12-10 20:23 UTC, after the last pass's read), unreleased past v0.10.0; forks and open issues re-read at 48 and 20
- 2026-12-16 - Re-verification on the pushed signal: no default-branch commit since the 12-13 read's #214 (2026-12-10, carried by the 2026-12-14 09:48 UTC push), the release train still v0.10.0, and forks re-read to 46 with open issues at 20 as of 2026-12-16
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec train re-confirmed at v0.10.0 (the spec-status table naming it the current Python reference implementation, PyPI unchanged at 0.10.0 uploaded 2026-12-06), pypistats' trailing-month figure re-read at 454 as of 2026-12-20, another rolling-window reading taken as no trend, the footprint still the single 1-point Show HN, the TypeScript verifier's evidence-mode parity still open (its newest commit 2026-11-06), and forks and open issues re-read at 46 and 20 with the default branch still quiet since #214 (2026-12-10), unreleased past v0.10.0; the repository reference line's stale forks and pushed figures moved with the re-read
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec train re-confirmed at v0.10.0 (PyPI unchanged at 0.10.0 uploaded 2026-12-06), pypistats' 2026-12-27 re-read returning the identical 538 trailing-month figure (recorded unchanged rather than refreshed), the footprint still the single 1-point Show HN, the TypeScript verifier's evidence-mode parity still open (its newest commit 2026-11-06), and forks and open issues re-read at 46 and 20 with the default branch still quiet since #214 (2026-12-10), unreleased past v0.10.0; the Status as-of dates and the re-read reference lines moved with the re-reads

- 2027-01-01 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec train re-confirmed at v0.10.0 (PyPI unchanged at 0.10.0 uploaded 2026-12-06, the spec-status table still naming it the current Python reference implementation), pypistats' trailing-month figure re-read at 559 as of 2027-01-01 (the rolling window moving off the identical 538 the 2026-12-27 re-read returned), another reading taken as no trend, the footprint still the single 1-point Show HN, the TypeScript verifier's evidence-mode parity still open (its newest commit 2026-11-06), and forks and open issues re-read at 46 and 20 with the default branch still quiet since #214 (2026-12-10), unreleased past v0.10.0; the Status as-of dates and the re-read reference lines moved with the re-reads

## See also

- [MCP](../mcp/index.md) - the tool transport this contract gates
- [Unified Harness Protocol (UHP)](../uhp/index.md) - the other conformance-first young spec in this category
- [Cordum](../../control-planes/cordum/index.md) - the control plane that consumes PIC verifications
- [Protocols Feature Matrix](../protocols-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/pic-standard/pic-standard - repository facts: 69 stars (as of 2026-10-13), 46 forks, Apache-2.0, created 2026-01-08, pushed 2026-12-14 at the repository level with #214 (2026-12-10) the default branch's newest commit (GitHub API, re-read 2027-01-01)
- https://raw.githubusercontent.com/pic-standard/pic-standard/main/README.md - the contract fields, the Slack payment example, evidence semantics, and the v0.9.0 milestone (fetched 2026-10-11)
- https://raw.githubusercontent.com/pic-standard/pic-standard/main/docs/spec-status.md - the version table from RFC-0001 through v0.9.1, the wire-format stability record, and the spec-track statuses
- https://github.com/pic-standard/pic-standard/releases/tag/v0.9.1 - the v0.9.1 release notes: the on_allow hook, live-argument binding, and the 84-to-91 conformance expansion (fetched 2026-10-16)
- https://raw.githubusercontent.com/pic-standard/pic-standard/main/docs/independent-reviews/hermeticum-v0.8.3.md - the HERMETICUM stress-test provenance note: scope, non-certification statement, and attribution
- https://github.com/pic-standard/pic-standard-ts - the TypeScript verifier: corpus coverage for canonicalization, core, and trust sanitization, evidence mode open (GitHub API, as of 2026-10-11)
- https://pypi.org/pypi/pic-standard/json - version 0.10.0 uploaded 2026-12-06 (re-fetched 2026-12-27, unchanged)
- https://pypistats.org/api/packages/pic-standard/recent - 559 downloads in the trailing month as of 2027-01-01 (the recorded October window read 697 in the month ending 2026-10-10; re-reads 2026-11-15, 11-22, 12-08, 12-10, 12-13, 12-20, and 12-26 moved the rolling window, the 2026-12-27 re-read returned the identical 538 figure, recorded unchanged, and the 2027-01-01 re-read moved it to 559)
- https://hn.algolia.com/api/v1/search?query=%22PIC%20Standard%22%20agent&tags=story - the footprint scan: one 1-point Show HN (2026-01-13), re-fetched 2027-01-01, still the only hit
- https://github.com/pic-standard/pic-standard/releases/tag/v0.10.0 - the v0.10.0 release notes (secure defaults, 0.10.x the supported line, known limitations), fetched 2026-12-08
- https://github.com/pic-standard/pic-standard/releases/tag/v0.9.2 - the v0.9.2 release notes (the impact-binding security fix and the advisory it names), fetched 2026-12-08
