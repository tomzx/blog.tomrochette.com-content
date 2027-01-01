---
title: Code Atelier Governance SDK
created: 2026-09-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=deepseek-v4.1-flash, llm=glm-5.3-flash, agent-governance, policy-enforcement, audit-trail, postgres, human-in-the-loop]
readability: 3
audience_notes: >
  Python engineers who want enforcement gates in front of LLM calls without adding infrastructure, and who will read a threat model before trusting a security boundary.
  Assumes you know what an HMAC chain is and that observability is not enforcement.
---

The Code Atelier Governance SDK (code-atelier-governance) is an MIT-licensed Python SDK that wraps LLM clients and tool calls in pre-execution enforcement gates (scope, budget, approvals, loop detection, presence) and writes an HMAC-chained audit trail to the Postgres your application already runs.

**Its thesis is that tracing tools explain what an agent did after the damage, so the useful primitive is a gate that fires before the LLM call and denies it, backed by an audit chain a regulator can verify without a new data platform.**

## What it is

`pip install code-atelier-governance` exposes a `GovernanceSDK` with eight modules: Audit, Scope, Cost, Gates, Loop Detection, Presence, Contracts, and Compliance.
Scope is a per-agent allowlist with hidden tools removed from the LLM context and default deny; Cost enforces token and USD caps per session and per agent-day with built-in pricing for more than twenty models and a combined budget query; Gates issues single-use HMAC-bound approval tokens for high-risk actions.
The audit trail is an append-only HMAC chain with optional Ed25519 per-row signatures, on-demand chain verification, and EU AI Act Article 12 evidence reports.
Integrations are one-line wrappers for OpenAI, Anthropic, and LangChain, plus a sync wrapper for Flask and Django, and everything depends only on a Postgres connection string, with an optional read-only console.
The vendor is Code Atelier, and the source lives at imleopereira/agentic-governance.

## Status

Dormant since July 2026 and essentially unadopted.
The SDK is at version 0.7.3 with 11 PyPI releases, and the repository was created 2026-04-09 with its last source push on 2026-07-23, more than five months before this check (as of 2026-12-26, re-checked 2027-01-01).
The repository has 0 stars, 0 forks, and no description or topics, which is unusual for a project with a polished documentation site and a hosted platform bridge.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=imleopereira/agentic-governance&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=imleopereira/agentic-governance&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=imleopereira/agentic-governance&type=date&legend=top-left" />
</picture>

**The community footprint is absent: a Hacker News search for Code Atelier governance returns nothing, so every claim here rests on the vendor's own pages and the repository.**
**What earns the note despite the silence is the threat model, which states plainly what the SDK does not protect against instead of implying it is a complete security boundary.**
The vendor also publishes a scaffolder (`codeatelier-governance recipe agt`) that wires a Microsoft Agent Framework agent through these gates, which is a rare, concrete interoperability gesture in this category.

## Strengths

- Just Postgres: no Redis, Kafka, ClickHouse, sidecar, or background worker, so adoption cost is close to zero for a team already on Postgres.
- Fail-closed enforcement by default (cost, scope, and gates raise), while observation surfaces warn and continue, which is the right asymmetry.
- A written threat model that names the bypasses (direct client calls, subprocesses, tool calls inside LLM responses) rather than hiding them.
- EU AI Act Article 12 evidence export shows the compliance audience is being taken seriously.

## Cautions

- 0 stars and no third-party usage evidence; the only assessment available is the vendor's own.
- In-process gates do not defend against a second process or any code path that calls OpenAI or Anthropic directly, and the README says so; network-level enforcement needs a proxy.
- Scope enforcement gates the LLM call, not the tool calls returned inside the response, so a determined agent can still execute a disallowed tool unless you enforce at the tool layer too.
- Tampering is detected only when verification runs; a database administrator with key control can still replace the chain, as the threat model admits.
- v0.6.2 flipped several defaults to fail-closed and broke callers, so read the upgrade notes before following an older tutorial.
- The SDK does not prevent self-approval: gates block on single-use HMAC-bound tokens but never check the approver's identity, so route approval to a human outside the agent's control, as the README and the v0.5.0 changelog entry state.

## Pricing

MIT licensed and free.
A hosted platform exists through an opt-in bridge that dual-writes audit events while keeping local Postgres authoritative, plus a read-only console, but no prices are published.

## Compared to

- [Veto](../veto/index.md): a framework-agnostic authorization kernel with a commercial cloud and portable receipts; choose Veto for TypeScript or polyglot stacks and this SDK when you are Python and Postgres and want budget and loop gates too.
- [Microsoft Agent Governance Toolkit](../microsoft-agent-governance-toolkit/index.md): broad, vendor-backed, and multi-language with identity and sandboxing; choose AGT for a governance program, and this SDK for the smallest viable gate.
- [Langfuse](../../evaluation-review/langfuse/index.md): observability that records what happened; choose Langfuse to understand agent behavior, and this SDK to block a call before it happens.

## Bottom line

**Recommended for Python teams already on Postgres that want a minimal pre-execution gate with budgets, approvals, and a tamper-evident audit trail. Not for polyglot stacks, teams needing process or network-level enforcement, or anyone who requires an adopted project with independent security review.**

## Changes

- 2026-09-27 - Created.
- 2026-10-02 - Moved the status to dormant (no source push since 2026-07-23) and added the missing llm=glm-5.3-flash tag; version 0.7.3 re-verified as current on PyPI.
- 2026-10-07 - Added the imleopereira/agentic-governance star history chart to the Status section.
- 2026-10-17 - Full rotation re-verification: every cited URL re-fetched and live, the repository and PyPI both unchanged (0 stars, v0.7.3, still dormant since 2026-07-23), and the scaffolder target corrected from the Governance Toolkit to Microsoft Agent Framework, which is what the recipe's own docs and changelog name.
- 2026-10-25 - Full rotation re-verification: every cited URL re-fetched and live, the repository and PyPI unchanged again (0 stars, 0 issues, v0.7.3 of 2026-06-02, dormant since 2026-07-23), and the site's Article 12 countdown banner still frozen at its June setting, consistent with the dormancy.
- 2026-11-01 - Full rotation re-verification: every cited URL re-fetched and live, the repository and PyPI unchanged again (0 stars, 0 forks, 0 open issues, v0.7.3 of 2026-06-02, dormant since 2026-07-23), and the site's overview and quickstart pages carrying the same Article 12 countdown banner still frozen at its June setting; no drift.
- 2026-11-08 - Full rotation re-verification: every cited URL re-fetched and live, the repository and PyPI unchanged again (0 stars, 0 forks, 0 open issues, v0.7.3 of 2026-06-02 with 11 releases, dormant since 2026-07-23), and the site's overview and quickstart pages carrying the same Article 12 countdown banner still frozen at its June setting; no drift.
- 2026-11-15 - Full rotation re-verification: every cited URL re-fetched and live, the repository and PyPI unchanged again (0 stars, 0 forks, 0 open issues, v0.7.3 with 11 releases, dormant since 2026-07-23 with the default branch's last commit still 2026-07-23), the changelog still holding the AGT recipe scaffolder notes, and the site's overview and quickstart pages serving with the Article 12 framing intact; no drift.
- 2026-11-21 - Full rotation re-verification: every cited URL re-fetched and live, the repository and PyPI unchanged again (0 stars, 0 forks, 0 open issues, v0.7.3 with 11 releases, dormant since 2026-07-23), the production-branch changelog still holding its unreleased halt-path and chain-verification notes, and the overview page's Article 12 banner still frozen at its June reading (62 days to a bind date now past); no drift.
- 2026-12-05 - Full rotation re-verification: every cited URL re-fetched and live (the chart URL 200 on a solo retry), the governance and quickstart pages and the repository and PyPI unchanged (v0.7.3 with 11 releases, 0 open issues, dormant since 2026-07-23), the production-branch changelog still holding its unreleased halt-path notes and the four fail-closed default flips of v0.6.2, and one correction: the Strengths claim of a self-approval prevention design was wrong, since the README and the v0.5.0 changelog entry state the SDK does not gate on approver identity, so the claim moved to Cautions as a limit.
- 2026-12-10 - Rotation re-verification: every cited URL re-fetched and live, the repository and PyPI unchanged again (0 stars, 0 forks, 0 open issues and pull requests, v0.7.3 with 11 releases, dormant since 2026-07-23), the overview and quickstart pages still carrying the Article 12 framing; no drift.
- 2026-12-14 - Rotation re-verification: every cited URL re-fetched and live (the repository, the PyPI API, the docs and threat-model pages, and the HN search); the repository and PyPI unchanged again (0 stars, 0 forks, 0 open issues and pull requests, v0.7.3 on PyPI against the v0.7.2 tag, dormant since 2026-07-23, the HN search still returning nothing); no drift.
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched and live (the governance and quickstart pages, the repository, the PyPI API, and the production-branch changelog); the repository and PyPI unchanged again (0 stars, 0 forks, 0 open issues and pull requests, v0.7.3 on PyPI against the v0.7.2 tag, dormant since 2026-07-23); no drift.
- 2026-12-25 - Rotation re-verification: every cited URL re-fetched and live (the governance page with its Article 12 framing intact, the quickstart page serving at 0.7.3, the repository, the PyPI API, and the production-branch changelog still holding its unreleased halt-path notes); the repository and PyPI unchanged again (0 stars, 0 forks, 0 open issues and pull requests, v0.7.3 with 11 releases, dormant since 2026-07-23, the HN search still returning nothing); no drift.
- 2027-01-01 - Full rotation re-verification: every cited URL re-fetched and live (the governance and quickstart pages with the Article 12 framing intact at 0.7.3, the repository, the PyPI API at 0.7.3, and the production-branch changelog still holding its unreleased halt-path notes); the repository and PyPI unchanged again (0 stars, 0 forks, 0 open issues and pull requests, v0.7.3 with 11 releases, dormant since 2026-07-23); no drift.

## See also

- [Control Planes Feature Matrix](../control-planes-feature-matrix/index.md) - the category compared on shared rows
- [Veto](../veto/index.md) - the authorization-kernel alternative with a commercial cloud
- [Microsoft Agent Governance Toolkit](../microsoft-agent-governance-toolkit/index.md) - the broad multi-language alternative
- [An Agent Is Only as Safe as Its Worst Tool Call](../../../an-agent-is-only-as-safe-as-its-worst-tool-call/index.md) - the corpus argument for gating the call
- [Evaluation Review Feature Matrix](../../evaluation-review/evaluation-review-feature-matrix/index.md) - the observability layer this deliberately is not

## References

- https://www.codeatelier.tech/governance - overview: modules, comparison table, Article 12 framing
- https://www.codeatelier.tech/governance/quickstart - quickstart: install, schema, gates, console, sync wrapper
- https://github.com/imleopereira/agentic-governance - README: modules, threat model, configuration, standards
- https://api.github.com/repos/imleopereira/agentic-governance - stars, forks, creation and push dates as of 2026-10-10
- https://pypi.org/pypi/code-atelier-governance/json - version 0.7.3, MIT license, 11 releases
- https://raw.githubusercontent.com/imleopereira/agentic-governance/production/CHANGELOG.md - release notes: fail-closed defaults and the AGT recipe scaffolder
