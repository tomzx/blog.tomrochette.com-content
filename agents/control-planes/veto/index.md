---
title: Veto
created: 2026-09-27
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=deepseek-v4.1-flash, llm=glm-5.3-flash, agent-authorization, policy-enforcement, tool-calls, human-in-the-loop, open-source]
readability: 3
audience_notes: >
  Engineers who want risky agent actions (refunds, exports, record changes, outbound messages) stopped or held before they run, and who are weighing a small open-source project whose hosted cloud closes on 2027-03-01.
  Assumes you already wrap agent tools in code and understand the difference between authentication and authorization.
---

Veto (PlawIO/veto) is an Apache-2.0 authorization layer that wraps an agent's tools and returns allow, deny, warn, or require-approval verdicts from deterministic YAML rules before the tool handler runs, with its hosted Veto Cloud closing on 2027-03-01.

**Its thesis is that authentication says who the agent is and sandboxing says where it runs, but neither answers whether this specific action should execute, so Veto inserts the missing authorization gate between intent and side effect and records a tamper-evident receipt for each decision.**

## What it is

`protect(tools)` in TypeScript or `pip install veto` in Python wraps a tool set; Veto loads `./veto/veto.config.yaml` and `./veto/rules/*.yaml` if present and otherwise applies observe-mode safe defaults so suspicious shell, file, database, and money patterns are logged rather than silently blocked.
Rules support actions `block`, `allow`, `warn`, `log`, and `require_approval`, and the README publishes a runtime adapter matrix covering the Vercel AI SDK, OpenAI Agents, LangChain and LangGraph, MCP, Browser Use, OpenClaw, Claude SDK, Google ADK, Mastra, AutoGen, and CrewAI.
Policy can be authored in plain English and compiled to reviewed YAML, but the LLM drafting step is explicitly outside the authority path; decisions are deterministic.
Everything runs local-first, including a self-hostable evaluation server and an offline-verifiable `veto.receipt/1` chain, and BYOC deployments keep policy and decision rows in the customer plane.
It is made by Plaw, Inc. (US), which lists Veto as an EU AI Pact signatory.

## Status

Active product; the open-source repository woke up.
The repository was created 2026-01-02 and sits at 14 stars and 2 forks as of 2026-11-05, with no open pull requests and no open issues as of 2026-12-26 (none on 2026-12-25, 2 open pull requests on 2026-12-22; earlier reads took GitHub's open-item count for open issues), and after 113 days of silence (no push since 2026-06-18) it received five release-engineering commits on 2026-10-09: CI moved to Depot, npm trusted publishing enabled, a first receipt package staged with provenance, and a Neon Postgres receipt persistence example, and on 2026-10-14 the revival gained its first feature commit (runtime action SDK clients, PR 252), followed by a docs-only commit on 2026-10-30 (a Neon logo and README link, PR 260); the tag drought ended on 2026-12-24 with the sdk-py@0.19.0 release, the first published release since veto-sdk@2.9.3 (2026-05-07), whose strict mode now refuses every tool call until its rules can be used (0.15.3 skipped an unusable rule file and let the calls run) and whose Veto Cloud path asks the server on every allowed call and refuses when the server is down. On 2026-12-28 the revival shipped its first multi-package wave, eight releases in one day (sdk-py@0.20.0, veto-sdk@2.17.0, veto-cli@1.18.1, veto-bash@0.2.4, create-veto-app@0.3.0, veto-spend-capsule-protocol@0.2.3, veto-receipt-protocol@0.2.3, and openclaw-veto@0.2.25), and its release notes announce the hosted version's closure on 2027-03-01 with existing keys honored until then.
The push of 2026-11-03 is pull request 261 (release jobs on Depot runners), merged since the 2026-12-22 read; master's newest commits moved on 2026-12-28 to the release chore minting the eight-package wave (#277), the docs rewrite saying what Veto is and stopping the hosted pitch (#275), the CLI install fix downloading 54 packages instead of 137 (#276), the veto-bash fix answering MCP clients (#274), and the retired openclaw-veto package removed from the repository (#278), after the 2026-12-26 release chore minting sdk-py@0.19.1 (#267) beside the sdk-python homepage fix pointing the PyPI page at veto.so (#266), after the 2026-12-24 test fix leaving the schema compile out of the speed test (PR 265) beside the CI pinning every action to a commit (PR 264), after the 2026-12-19 merge of pull request 262 (Linux CI runners, Zod 4 supported alongside Zod 3, and release-branch refreshes preserved), which had held from the 2026-10-30 commit through 2026-12-10.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=PlawIO/veto&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=PlawIO/veto&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=PlawIO/veto&type=date&legend=top-left" />
</picture>

The hosted sell is ending: the 2026-12-28 release wave and README state the hosted version closes on 2027-03-01 with existing keys working until then, and the homepage now pitches a free, open-source tool the company maintains but does not sell, so the product's path forward is the local engine (re-read 2026-12-28).
**The public footprint is small: a Hacker News search for Veto returns nothing relevant, and the starred count is in the low tens, so adoption evidence comes from the product surfaces rather than the community.**
One operational wrinkle the README states plainly: Plaw does not yet control the unscoped `veto` npm name, so installs use the `veto-cli` package form until the transfer completes.

## Strengths

- Deterministic local evaluation by default, with no account, API key, or network needed for the core decision.
- Approval is bound to the exact action hash and policy hash, so a mismatched approval fails closed rather than rubber-stamping a different call.
- Offline-verifiable decision receipts and a published benchmark (p99 in microseconds for local single-rule and merged-pack evaluation) make the audit story concrete.
- Broad framework coverage and two SDKs mean the gate is one wrapper call, not a rewrite.

## Cautions

- The open-source project is small (14 stars) and its 2026-10-09 revival began as release engineering, with the first feature commit landing only on 2026-10-14 and still no new tag, so treat the community as nascent and the company as the support channel.
- The hosted version closes on 2027-03-01 and the site no longer sells it, so plan on the local engine; keys and approvals on the hosted path need migrating before that date, per the shutdown notes the README links.
- The README notes the unscoped `veto` npm name is not yet controlled by Plaw, which is a supply-chain detail to watch.
- Benchmarks are self-published and the comparison against another toolkit uses that toolkit's own published numbers, not a reproduced head-to-head.

## Pricing

The local Apache-2.0 engine is free, and the site now pitches Veto as a tool Plaw maintains but does not sell (re-read 2026-12-28).
Hosted, last read at $299 per month for 100,000 checks with $0.75 per 1,000 above plan (2026-11-01), closes on 2027-03-01, with existing keys working until that day.
Enterprise is custom, covering cloud, BYOC, on-prem, or isolated networks with HIPAA BAA, SSO, SCIM, and SLAs.
Beside the plans, the site sells three fixed-price policy packs (MCP Attack + Guard $1,500, Agent Refund Policy Pack $2,000, AI Act Article 50 Ready $750), a done-for-you services motion first recorded 2026-10-25, and the Hosted card now carries a three-button volume selector at $299 (selected), $1,499, and $3,999, with the check volumes for the two higher buttons unstated in the page's static HTML (re-verified 2026-12-22).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-27 | Developer | Introduced at $0/month, 5,000 checks, hard cap | https://veto.so/pricing |
| 2026-09-27 | Hosted | Introduced at $299/month, 100K checks, $0.75 per 1K overage | https://veto.so/pricing |
| 2026-10-25 | Policy packs | First recorded: three fixed-price packs, MCP Attack + Guard $1,500, Agent Refund Policy Pack $2,000, AI Act Article 50 Ready $750 | https://veto.so/ |
| 2026-11-01 | Hosted tier selector | First recorded: three volume buttons at $299 (selected), $1,499, and $3,999, check volumes unstated in the static HTML | https://veto.so/pricing |
| 2026-12-28 | Hosted | Discontinued: the hosted version closes 2027-03-01, existing keys work until then | https://github.com/PlawIO/veto/releases/tag/sdk-py@0.20.0 |

## Compared to

- [Microsoft Agent Governance Toolkit](../microsoft-agent-governance-toolkit/index.md): a broad multi-language governance program; choose AGT for identity, sandboxing, and compliance across stacks, and Veto for a single deterministic gate with portable receipts.
- [Code Atelier Governance SDK](../code-atelier-governance-sdk/index.md): a Python and Postgres SDK with HITL gates and an HMAC audit chain; choose it when your stack is Python and Postgres, and Veto when you want framework-agnostic wrapping, with the caveat that its hosted approval inbox closes 2027-03-01.
- [SettleBridge](../settlebridge/index.md): trust and settlement for agent-to-agent commerce; a different layer, since Veto authorizes a tool call while SettleBridge settles an economic obligation.

## Bottom line

**Recommended for teams that put money, data, or customer-facing actions behind a deterministic pre-execution gate with approval routing and verifiable receipts. Not for teams that need a full org control plane with budgets and chain of command, or that require a large open-source community before adopting.**

## Changes

- 2026-09-27 - Created.
- 2026-10-02 - Moved the repository status to dormant (no source push since 2026-06-18) while re-verifying the commercial site and pricing as unchanged; added the missing llm=glm-5.3-flash tag.
- 2026-10-07 - Added the PlawIO/veto star history chart to the Status section.
- 2026-10-10 - Moved the repository status from dormant to revived: five release-engineering commits on 2026-10-09 (CI, npm trusted publishing, a provenance-staged receipt package, a Neon Postgres example) after 113 days of silence, with no new tag; prices re-verified unchanged.
- 2026-10-16 - The revival gained its first feature commit (runtime action SDK clients, PR 252) on 2026-10-14, still with no new tag; the caution updated.
- 2026-10-25 - Full rotation re-verification: every cited URL re-fetched and live, the plan prices and the repository unchanged (still veto-sdk@2.9.3, no push since 2026-10-14), the README's adapter matrix and npm-name caveat confirmed, and the site's new fixed-price policy packs ($750 to $2,000) recorded in Pricing.
- 2026-11-01 - Full rotation re-verification: every cited URL re-fetched and live, the plan prices and policy packs unchanged, the repository carrying a docs-only commit on 2026-10-30 (a Neon logo and README link, PR 260) with still no new tag past veto-sdk@2.9.3, and the Hosted card's three-button volume selector ($299, $1,499, $3,999) recorded in Pricing and Price history as a first reading.
- 2026-11-11 - Full rotation re-verification: every cited URL re-fetched and live, the plan prices, policy packs, and the Hosted volume selector unchanged, the repository unchanged (14 stars, 2 forks, 2 open issues, still no push past 2026-11-03 and no new tag past veto-sdk@2.9.3), and the README's adapter matrix and npm-name caveat confirmed; no drift.
- 2026-11-20 - Full rotation re-verification: every cited URL re-fetched and live (the product and pricing pages, the docs redirect target, the repository and releases APIs), the plan prices, policy packs, and the Hosted volume selector unchanged, the repository unchanged (14 stars, 2 forks, 2 open issues, no push past 2026-11-03, no new tag past veto-sdk@2.9.3), and the README's adapter matrix, npm-name caveat, and EU AI Pact claim confirmed; no drift.
- 2026-12-05 - Full rotation re-verification: every cited URL re-fetched and live (the two chart URLs 200 on a solo retry), the plan prices, policy packs, and Hosted volume selector unchanged, the README's adapter matrix, npm-name caveat, and BYOC boundary plus the docs' approval-binding and offline-receipt statements confirmed, and the repository quiet with no new tag past veto-sdk@2.9.3; the open-item count corrected to 2 open pull requests (257 and 261) and no open issues, since GitHub's count includes pull requests, and the 2026-11-03 push read as the open CI pull request off the default branch, whose newest commit stays 2026-10-30.
- 2026-12-10 - Rotation re-verification: every cited URL re-fetched and live, the plan prices, policy packs, and Hosted volume selector re-read in the raw HTML and unchanged ($0, $299, $1,499, $3,999, $0.75 overage, the three packs at $1,500, $2,000, and $750 on the home page), and the repository quiet with no push past 2026-11-03 and no new tag past veto-sdk@2.9.3; no drift.
- 2026-12-14 - Rotation re-verification: every cited URL re-fetched and live, the plan prices re-read in the raw HTML unchanged ($0, $299, $1,499, and $3,999 behind the same JSX comment splits, the $0.75 overage and the 5,000-check free cap present); the repository quiet with no push past 2026-11-03 and no new tag past veto-sdk@2.9.3, and the HN search still returning nothing relevant; no drift.
- 2026-12-22 - Full rotation re-verification: every cited URL re-fetched and live, the plan prices re-read in the raw HTML unchanged ($0, $299, $1,499, and $3,999 behind the same JSX comment splits, the $0.75 overage and the 5,000-check free cap present), the three policy packs unchanged on the home page ($1,500, $2,000, $750), the README's adapter matrix (the Browser Use and OpenClaw rows included), the npm-name caveat, and the docs' approval and receipt content confirmed, and the repository holding at the 2026-12-19 merge of pull request 262 with no new tag past veto-sdk@2.9.3, 2 open pull requests and no open issues by the search API as of 2026-12-22; no drift.

- 2026-12-25 - The public source shipped its first release of the revival: sdk-py@0.19.0 (2026-12-24), the first published release since veto-sdk@2.9.3 (2026-05-07), and its notes carry two enforcement changes: strict mode now refuses every tool call until the rules can be used, where 0.15.3 skipped an unusable rule file and let the calls run, and the Veto Cloud path asks the server on every allowed call and refuses when the server is down; both open pull requests from the 2026-12-22 read (261 and 262's follow-ups) have merged and the counters read zero open.

- 2026-12-27 - Volatile refresh: sdk-py@0.19.1 (2026-12-26) is a packaging patch pointing the Python SDK's PyPI homepage at veto.so (#266) with its release chore the newest master commit (#267); no enforcement-surface change and the counters holding at zero open.

- 2026-12-28 - The hosted version is discontinued: the eight-package wave (sdk-py@0.20.0, veto-sdk@2.17.0, veto-cli@1.18.1, and five more) announces closure on 2027-03-01 with existing keys honored until then, the homepage stops selling, and veto-sdk@2.17.0 fixes the built-in data-access and communication rule sets whose patterns hid nothing (emails, SSNs, and US phone numbers now redacted by default; soc2-lite masks key prefixes and whole private keys).

## See also

- [Control Planes Feature Matrix](../control-planes-feature-matrix/index.md) - the category compared on shared rows
- [Microsoft Agent Governance Toolkit](../microsoft-agent-governance-toolkit/index.md) - the broad, vendor-backed alternative
- [Code Atelier Governance SDK](../code-atelier-governance-sdk/index.md) - the Postgres-only Python alternative
- [SettleBridge](../settlebridge/index.md) - the settlement-layer neighbor
- [An Agent Is Only as Safe as Its Worst Tool Call](../../../an-agent-is-only-as-safe-as-its-worst-tool-call/index.md) - why the interception point is the right place to enforce

## References

- https://veto.so/ - product framing, supported frameworks, EU AI Pact claim; the 2026-12-28 re-read pitches a free tool Plaw maintains but does not sell
- https://veto.so/pricing - Developer, Hosted, and Enterprise plans with dollar amounts (the hosted tiers ended by the 2026-12-28 shutdown announcement)
- https://github.com/PlawIO/veto - README: `protect()`, rules, adapter matrix, benchmarks, BYOC boundary
- https://api.github.com/repos/PlawIO/veto - stars, forks, issues, push dates as of 2026-10-10
- https://docs.veto.so - documentation: MAP artifacts, local runtime, receipts, adapters
- https://docs.veto.so/docs/getting-started/hosted - the hosted-shutdown page: closes March 1, and what to move before then
- https://api.github.com/repos/PlawIO/veto/releases - the 2026-12-28 eight-package wave (sdk-py@0.20.0 carrying the hosted shutdown and the rule-set fixes) after veto-sdk@2.9.3 (2026-05-07)
