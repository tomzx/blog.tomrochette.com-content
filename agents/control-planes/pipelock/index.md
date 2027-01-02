---
title: Pipelock
created: 2026-11-29
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, control-planes, policy-enforcement, egress-control, mcp, receipts, open-source, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who run coding agents or agent SDKs with real credentials in the environment and want the network boundary enforced and provable.
  Assumes you know what a forward proxy, an MCP tool call, and a Ed25519 signature are.
---

Pipelock (pipelab-org/pipelock) is an Apache-2.0 open-source agent egress firewall from Joshua Waldrep's PipeLab project, a single Go binary that sits inline between agents and the network, scanning mediated HTTP, WebSocket, MCP, and A2A traffic for secret exfiltration, prompt injection, SSRF, tool poisoning, and risky tool-call chains, and blocking, flagging, redirecting, or redacting each crossing under a mediator-signed action receipt.

**Its design point is verifiable egress control: the agent keeps its credentials and has no direct network route, the proxy holds the network and no secrets, and every decision leaves an Ed25519-signed receipt that a reviewer can verify offline with verifiers published in Go, TypeScript, Rust, and Python, while a public attack corpus scores the detections.**

## What it is

A single Go binary (Go 1.26+, about 31 MiB measured for the Linux build in its own comparison document) with a core under Apache-2.0 and the Enterprise features under Elastic License 2.0, shipped as a binary, Homebrew package, Docker image, Helm chart, and a Kubernetes sidecar launcher contract.
It scans outbound requests before DNS resolution (an ordered URL pipeline, 74 built-in DLP patterns for keys, tokens, wallet keys, and environment secrets, SSRF and rebinding protection, entropy checks, rate limits, and data budgets) and inbound responses (34 prompt-injection and control-poisoning patterns behind six normalization passes at the 2026-12-29 read, counts the 2026-12-30 README no longer states, with block, strip, warn, or ask actions), including token-by-token SSE streams from model gateways, which it terminates fail-closed on a detection.
On MCP it wraps stdio servers and bridges or proxies streamable HTTP with bidirectional scanning: tool policy (allow, deny, redirect, defer) runs before execution, a baseline tracks mid-session tool-description changes, integrity manifests pin server binaries by hash, and chain detection matches configured multi-call patterns.
Three presets set the posture (strict allowlist-only, balanced as the default, audit with ordinary policy warning and the core floors still blocking), with a hostile-model preset layered on strict for agents running uncensored or abliterated models.
Optional containment closes the direct route: `pipelock sandbox` uses Landlock and network namespaces on Linux and sandbox-exec on macOS, and `pipelock contain` manages a three-UID operator, proxy, agent model where the agent runs in a private network namespace with no route off-host.
Every mediated action can produce a receipt (verdict, policy hash, transport, scanner layer) in a hash-chained flight recorder with signed checkpoints, verifiable with `pipelock verify-receipt`, anchorable to Rekor, and summarized in a signed posture capsule.
Named integrations cover Claude Code, Codex, Cline, OpenCode, Pi, Zed, Cursor, VS Code, JetBrains, the OpenAI Agents SDK, Google ADK, AutoGen, CrewAI, and LangGraph, and the repository lists on the CNCF Landscape under Security and Compliance.

## Status

**Active.**
The default branch pushed 2027-01-01.
2 open issues and 8 open pull requests as of 2027-01-01.
Latest release v3.10.0, published 2027-01-01.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=pipelab-org/pipelock&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=pipelab-org/pipelock&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=pipelab-org/pipelock&type=date&legend=top-left" />
</picture>

## Strengths

- Evidence a reviewer can check without the vendor: signed receipts, cross-language verifiers (Go, TypeScript, Rust, Python) over one shared conformance corpus (including malformed and forgeable inputs), a free evidence viewer, and a standalone verifier, all in the free tier.
- A public, reproducible attack corpus scores the detections instead of a vendor claim, and the README's mode table states plainly what each preset lets through.
- The free tier is the whole security engine (detection, enforcement, containment, the seven-source kill switch, receipts, and verifiers); the paid tiers add named-agent operations and fleet governance.
- MCP control is deeper than a gateway's: tool policy before execution, session binding, binary integrity manifests, per-agent MCP budgets (total calls, retries, loop detection, wall-clock duration), and A2A card-poisoning detection.
- Its bypass-resistance document lists the evasion classes it handles and the ones it does not, which is the candid documentation this category rewards.

## Cautions

- It only sees traffic that crosses it: a tool that ignores proxy settings bypasses it unless sandbox, host containment, or network policy closes the direct route, and the README says so.
- The operator holds the signing key, so a keyholder can fabricate a clean chain; operator-independent evidence needs Rekor anchoring with pinned log keys, and the receipt specification states that the local anchor backend is not operator-independent, so evidence outside the operator's own log rests on the Rekor path.
- HTTPS inside CONNECT tunnels is scanned only under TLS interception with a trusted local CA; passthrough tunnels are checked at hostname level only, and the balanced preset lets formatless, encoded, or split data pass.
- The governance plane (Conductor: signed policy distribution, enrollment, remote kill, rollback, decision replay) is Enterprise under ELv2, and the operator dashboard's agent views are Pro, so fleet governance is a purchase.
- Workload-identity appraisal (AARP/SVID) is verifier-side only today, with no live allow or deny decision bound to it.
- A nine-month-old project with 39 stable releases, six advisories, a fresh owning organization, and one dominant author means pinning versions and reading advisories is part of running it.
- No adversarial third-party review exists; the independent write-ups are descriptive, and the one caution-rated evaluation was read through a search extract at creation, its site answering 403 again on 2026-12-07.

## Pricing

Community is free under Apache-2.0: the full security engine with one default security profile, no account, no telemetry.
Pro is a founding offer at $49 per month (list $99 per month or $490 per year), grandfathered for life for the first 50 customers, adding named security profiles with separate policies, budgets, and audit trails, the operator dashboard, per-agent baselines, and per-agent sandbox overrides, with a 30-day free trial.
Enterprise is priced by on-ramp as of 2026-11-29: a $5,000 sixty-day evaluation credited toward year one if signed within 30 days, or a $15,000 year-one design-partner tier, adding the Conductor fleet control plane, the signed evidence sink, and mTLS follower enrollment under ELv2.
Assess is a separate annual license at $999 per year as of 2026-12-07 that works with any tier: `pipelock assess` runs against the deployment and returns a full security assessment with server-specific findings, remediation guidance, and an offline-verifiable attestation and badge that the free verifier re-checks.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-11-29 | Community | Introduced at $0, Apache-2.0 core | https://pipelab.org/pricing/ |
| 2026-11-29 | Pro | Recorded at $49/month founding offer ($99/month list, $490/year) | https://pipelab.org/pricing/ |
| 2026-11-29 | Enterprise | Recorded at $5,000 for a 60-day evaluation and $15,000 year one | https://pipelab.org/pricing/ |
| 2026-12-07 | Assess | Recorded at $999/year as a separate license working with any tier (first read on the pricing page, now titled Free, Pro, and Assess plans) | https://pipelab.org/pricing/ |

## Compared to

- [OpenAPPA](../openappa/index.md): OpenAPPA labels what an agent reads and checks each tool call against information-flow policy inside the agent's path; Pipelock judges what leaves the machine with DLP and injection scanning at the network boundary; choose OpenAPPA for label-based disclosure control, Pipelock for enforced egress with receipts.
- [IBM ContextForge](../ibm-contextforge/index.md): ContextForge is the authenticated MCP, A2A, and REST gateway with RBAC and rate limits; Pipelock's own comparison says it does not replace MCP identity gateways; choose ContextForge for one governed door, Pipelock for content inspection and containment of what agents send out.
- [CC Safety Net](../cc-safety-net/index.md): CC Safety Net parses a shell command before it runs at the agent's hook; Pipelock watches the traffic the command produces; they stack, since neither sees the other's surface.

## Bottom line

**Recommended for teams that run coding agents or agent SDKs with live credentials and want network-enforced egress control, MCP tool policy, and receipts they can verify offline.**
Not for anyone who needs operator-independent evidence today, a governance plane for agents that cannot be routed through a proxy, or an open-source fleet control plane (Conductor is ELv2).

## Changes

- 2026-11-29 - Created from the coordinator handoff (the revived ai-for-developers list routed it here), profiling the Apache-2.0 agent egress firewall with its signed action receipts and the public agent-egress-bench corpus, with the receipt specification's keyholder limit and the fresh-organization and advisory record as the critical angles.
- 2026-12-03 - No release past v3.8.0; the default branch pushed 2026-12-03 with an opt-in sending of derived context categories to checkers, checker outcomes printed to stderr in sandbox and MCP scan, and test stabilization; the counters refreshed (9 open issues and pull requests as of 2026-12-03).
- 2026-12-07 - First full rotation re-verification: every cited URL re-fetched (the debono.co.jp evaluation 403 again, the pricing page, benchmark page, receipt specification, README, comparison document, Help Net Security article, and the zero-relevant-story Hacker News search all live and re-grounded), the six advisories (one high, three medium, two low) and the 39 stable releases among the 40 most recent unchanged; the pricing page now titled Free, Pro, and Assess plans and carrying a separate Assess license at $999 per year, recorded in Pricing and the price history; the verifier languages named (Go, TypeScript, Rust, Python) and the receipt-specification caution re-grounded on its line that the local anchor backend is not operator-independent, the still-being-proven wording no longer on the page; the Status counters refreshed to 6 open issues and pull requests with the default branch pushed 2026-12-07 (#2390).
- 2026-12-11 - Volatile refresh: the default branch retired the external prompt-injection checkers (#2401) and kept refusals neutral with effective settings reported (#2400), both unreleased; the counters refreshed (4 open issues and pull requests, 3 of them issues).
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched, all live or answering their documented walls (the debono.co.jp evaluation 403 again); the release line unchanged with v3.8.0 (2026-11-10) still latest and the six advisories standing; the pricing page re-read with every figure carrying ($0 Community, Pro $49 per month founding against the $99 list and $490 per year, the $5,000 evaluation and $15,000 design-partner on-ramps, $25,000 per year enterprise, Assess $999 per year) and the price history gaining no row; the counters refreshed by type (4 open issues and 4 open pull requests as of 2026-12-15, pushed 2026-12-15).
- 2026-12-16 - Volatile refresh: the 2026-12-15 commits added a metrics surface showing secret-egress activity and recorder health (#2431), taught the MCP client to distinguish repeated tool rejections from drift (#2432), and let the scanner pass Microsoft identity refresh tokens to their issuer (#2435); the counters refreshed (4 open issues and 6 open pull requests as of 2026-12-16, pushed 2026-12-16).
- 2026-12-17 - Volatile refresh with enforcement-surface growth, unreleased: the default branch signs MCP egress decisions across transports (#2445), secret-egress decisions across HTTP transports (#2447), and WebSocket egress decisions and stats (#2444), extending the signed receipt over each mediated transport; the counters refreshed (6 open issues and pull requests, 4 of them issues and 2 of them pull requests) with the repository pushed 2026-12-17.
- 2026-12-18 - Volatile refresh with enforcement-surface growth, unreleased: the default branch signs HTTP proxy egress decisions in pipelock run (#2451) beside the v3.9.0 release preparation chore (#2450) and the fix allowing local and private upstreams under signed egress evidence (#2449); the counters refreshed (11 open issues and pull requests, 4 of them issues and 7 of them pull requests) with the repository pushed 2026-12-18.
- 2026-12-22 - Volatile refresh: v3.9.0 (2026-12-21) shipped the removal the 2026-12-18 refresh watched prepare, taking the Instruction Downgrade response pattern out of the defaults, all seven presets, and the quickstart, a default-blocking-surface change, beside main's newest commits of 2026-12-22 (the taint fix no longer holding publishes after an ordinary read, #2491, and the race-test splits, #2494 and #2495).
- 2026-12-23 - Volatile refresh: main's newest commits moved to the opt-in Preview update channel switched off by default (#2509) and the container pre-ship start fix (#2508); the counters refreshed by type (4 open issues, 8 open pull requests as of 2026-12-23).
- 2026-12-27 - Volatile refresh: the default branch moved to the 2026-12-27 commits (metrics tests verifying exported samples and independent scrapes, #2623, the contain fix closing forwarded connections once on cancellation, #2622, and the assess report-test refactor, #2621); the counters refreshed by type (3 open issues, 7 open pull requests as of 2026-12-27) with v3.9.0 holding as the latest release.
- 2026-12-29 - Volatile refresh: the default branch moved to the 2026-12-29 commits (the config change stopping the per-site request limit in new ordinary configs, #2663, beside the stopped-response lookup fix, #2662, and the contain error-reporting fix, #2661); the counters refreshed by type (2 open issues, 6 open pull requests as of 2026-12-29) with v3.9.0 holding as the latest release.
- 2027-01-01 - The release train moved to v3.10.0 (2027-01-01), a governance-surface release: balanced and audit configs and the agent presets moved to an unlimited per-site request limit, balanced's publish hold after an untrusted read narrowed to protected targets, taint-ask decisions refusing immediately instead of waiting at a terminal, built-in phrase checks off by default, and integrity manifests extended over Git hooks and configuration; main's newest commits add the ML-DSA release-signature check (#2694) and ML-KEM-1024 escrow evidence encryption (#2691); the counters refreshed by type (2 open issues, 8 open pull requests as of 2027-01-01).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Control Planes Feature Matrix](../control-planes-feature-matrix/index.md) - the category comparison this note joins
- [OpenAPPA](../openappa/index.md) - the information-flow gate on the reading side of the same problem
- [IBM ContextForge](../ibm-contextforge/index.md) - the MCP identity gateway Pipelock says it does not replace
- [CC Safety Net](../cc-safety-net/index.md) - the command-level guard that stacks with it
- [Sandboxing Feature Matrix](../../sandboxing/sandboxing-feature-matrix/index.md) - the isolation layer its sandbox and containment modes borrow from

## References

- https://github.com/pipelab-org/pipelock - README: modes, scanner pipeline, MCP wrapping, containment, receipts, Conductor, license split
- https://pipelab.org/pipelock/ - the product overview: the privileged and untrusted zones, MCP controls, enforcement framing
- https://pipelab.org/pricing/ - the Community, Pro, Enterprise, and Assess tiers with their prices as of 2026-11-29 (Assess read 2026-12-07)
- https://pipelab.org/learn/action-receipt-spec/ - the receipt specification and its trust limits (a keyholder can fabricate a clean chain)
- https://pipelab.org/gauntlet/results/ - the agent-egress-bench public results (268 cases, 18 categories, snapshot 2026-10-02)
- https://github.com/pipelab-org/pipelock/blob/main/docs/bypass-resistance.md - the evasion classes handled and not handled
- https://github.com/pipelab-org/pipelock/blob/main/docs/comparison.md - the decision-location, enforcement-location, evidence-provenance comparison
- https://api.github.com/repos/pipelab-org/pipelock - the open issue and pull request counts and the push date
- https://github.com/pipelab-org/pipelock/releases - v3.10.0 (2027-01-01) and the stable release record
- https://github.com/pipelab-org/pipelock/security/advisories - the six published advisories as of 2026-11-29
- https://www.helpnetsecurity.com/2026/05/04/pipelock-open-source-ai-agent-firewall - independent coverage of the capability-separation design
- https://debono.co.jp/media/pipelock-agent-egress-kensa - the caution-rated third-party evaluation (403 to every fetch at creation and again on 2026-12-07, read through a search extract)
