---
title: Cordum
created: 2026-10-07
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, control-planes, governance, safety-kernel, approvals, claude-code, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers who want a job-dispatch control plane that holds risky agent actions before workers run, and teams deciding whether a source-available license is acceptable.
  Assumes you know what a safety gate, a human approval step, and a source-available license are.
---

Cordum (cordum-io/cordum) is a BUSL-1.1 source-available agent control plane from Cordum Inc. whose safety kernel evaluates every job and returns ALLOW, DENY, or REQUIRE_APPROVAL before a worker runs, with a Claude Code hook path (Cordum Edge) that applies the same model to local tool calls.

**Its pitch is policy before action: the scheduler and safety kernel sit in the dispatch path, so a destructive job is held for an approval bound to its exact action hash instead of logged after the fact.**

## What it is

A Docker Compose or Helm deployment of six services (API gateway, scheduler, safety kernel, workflow engine, context engine, React dashboard) connected over NATS and Redis, with workers joining through CAP (Cordum Agent Protocol) SDKs for Go, Python, and Node.
Declarative YAML policies map risk to verdicts, a policy simulator replays rules against historical jobs, and a built-in MCP server adds tenant-scoped tool discovery with an opt-in policy gate before tool calls.
Cordum Edge is the developer entry point: `cordumctl edge claude` installs a command hook and a local agent daemon so Claude Code shell and file actions are allowed, denied, or held for approval, and a destructive retry must match a resolved approval audit event for the same tenant, approval reference, and action hash.
The site now headlines the same model as the Action Firewall, and the vendor sibling CordClaw extends it to OpenClaw: an Apache-2.0 plugin and localhost daemon that hook the OpenClaw gateway at four points (agent start, prompt build, tool call, message write) and return one of five typed decisions (ALLOW, DENY, THROTTLE, REQUIRE_HUMAN, CONSTRAIN), with connected-mode routing through Cordum policy still marked in progress and result gating roadmap.
Enterprise features (SSO, SCIM, advanced RBAC, SIEM export, legal hold) ship in the core and unlock by license entitlement.

## Status

Active and young: 509 stars and 34 forks as of 2026-10-10, with 23 open issues and pull requests (13 issues and 10 pull requests by the search API) as of 2026-12-29, the same counts as 2026-12-28 and 2026-12-23, and the latest default-branch push on 2026-12-19 (the vite 8.4.4 dev-dependency bump in the TypeScript SDK, #622, after the 2026-12-01 integration/next batch 11), with the 2026-12-16 and 2026-12-22 repository pushes off it (after the 2026-12-15 off-branch push and the 2026-12-09 off-branch push with the integration/next branch gone, its compare answering Not Found), created 2026-01-11, latest tagged release v1.3.2 (2026-11-26, a security patch cut from the release/1.3 branch), with the CAP SDKs versioned separately at 2.19.0 (2026-11-29, published to PyPI and npm the same day after four months at 2.17.0).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=cordum-io/cordum&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=cordum-io/cordum&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=cordum-io/cordum&type=date&legend=top-left" />
</picture>

**The community footprint is close to absent: the founder's Show HN for Cordum Edge drew 1 point and zero comments, so the adoption evidence is the star count and the release work rather than organic discussion.**
The vendor site is candid in one direction ("no anonymous-customer totals, invented benchmarks, or maturity shortcuts") while the README leans on unsourced Gartner statistics, so read the docs and the repository rather than either marketing surface.

## Strengths

- The three-verdict model is enforced at dispatch, before the worker starts, which is the correct place to stop damage and the same design point SIDJUA argued for while it was alive.
- Approval provenance is the strongest detail in the category: Edge does not trust an approval store alone, it requires the resolved approval audit event matching tenant, reference, and action hash.
- The deployment story is production plumbing from day one: cosign-signed multi-arch images, a Helm chart on Artifact Hub, TLS generation, and a smoke test that exercises an actual approval workflow.
- Edge gives Claude Code users the same gate locally today, which most planes here cannot offer without their platform.

## Cautions

- BUSL-1.1 is source-available, not open source: internal use is free, offering it as a competing hosted service is not, and the code converts to Apache-2.0 only at the 2029 change date.
- The quickstart ships default credentials (admin with a published dev password) and a compose path with user auth off, safe for a demo and wrong for exposure; the README says to change them, so read it before you expose anything.
- The public surface is essentially one founder's voice, the HN thread drew nobody, and 509 stars nine months in is modest, so treat adoption as unproven.
- The tagged release train went four months quiet (v1.1.0 in June) before v1.2.0 landed on 2026-10-17 with scheduler lock-fence and audit-exporter fixes, and the README's comparison table against Guardrails AI and NeMo Guardrails is the vendor's own drawing, not a benchmark.

## Pricing

Community is free and self-hosted with the full control plane, capped at 3 workers, 3 concurrent jobs, 500 requests per second, single-approver gates, and 7-day audit retention.
Team adds capacity (25 workers, 2,000 requests per second, multi-approver gates, 90-day retention, SSO) by contacting sales, with no dollar price published.
Enterprise is custom (unlimited workers, 10,000 requests per second, RBAC, audit export, legal hold, support SLA).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-07 | Community | Recorded at $0, self-hosted with capacity caps | https://cordum.io/pricing |

## Compared to

- [Agent Control](../agent-control/index.md): both gate before execution, but Agent Control decorates functions inside your code while Cordum governs jobs at a scheduler boundary and ships its own worker runtime; choose Agent Control for in-code hooks across frameworks, Cordum for fleet dispatch with approvals.
- [Veto](../veto/index.md): a local-first authorization kernel wrapping tool calls with receipts; choose Veto for a minimal in-process gate, Cordum when jobs need scheduling, workflows, and multi-approver gates.
- [Paperclip](../paperclip/index.md): the company control plane with budgets and org charts; Paperclip manages the work, Cordum gates the actions.

## Bottom line

**Recommended for teams standardizing approval-gated agent jobs across a fleet who accept a source-available license and want the Claude Code Edge path today.**
Not for OSI-only shops, and not for anyone who needs an adopted project with independent validation, because the community footprint is not there yet.

## Changes

- 2026-10-07 - Created from the awesome-ai-governance entrant scan, profiling the source-available dispatch-time control plane and its Claude Code Edge firewall.
- 2026-10-17 - Full rotation re-verification: every cited URL re-fetched and live, pricing unchanged, the CAP repo re-checked (Apache-2.0, pushed 2026-10-12, SDKs still 2.17.0), the vendor's new CordClaw OpenClaw adapter recorded per the sibling fold, and the site's Action-Firewall framing noted.
- 2026-10-21 - Release train moved to v1.2.0 (2026-10-17), scheduler lock-fence and audit-exporter fixes, ending the four-month v1.1.0 hold; the train-lags caution rewritten.
- 2026-10-28 - Full rotation re-verification: every cited URL re-fetched and live except the three cordum.io pages, which refused fetchers this run (403 to plain and browser user agents), so the vendor-site, pricing, and CordClaw state stands as last read 2026-10-17; v1.2.0 and the CAP SDKs (2.17.0 on both PyPI and npm) unchanged.
- 2026-11-07 - Full rotation re-verification: every cited URL re-fetched and live, including the three cordum.io pages that refused fetchers last run, with pricing, tier caps, and the CordClaw page unchanged (connected-mode still in progress, result gating still roadmap); no release since v1.2.0 with the CAP SDKs holding at 2.17.0 on both registries, the Show HN thread still 1 point with zero comments, and the push date corrected to the default branch's 2026-10-28 under the side-branch ruling.
- 2026-11-13 - Release train moved to v1.3.1 (2026-11-11, published in full after v1.3.0's publish run stopped at the demo-quickstart-worker vulnerability scan, so 1.3.1 is the first complete 1.3 artifact set): the MCP approval store's outage errors now return -32096 with a fixed `approval store unavailable` reason instead of the raw Redis error with internal host and port; the counters refreshed (28 open issues, default-branch push 2026-11-12).
- 2026-11-20 - Counters refreshed (15 open issues, the 2026-11-19 repository push landing on side branches with the default branch's latest commit still 2026-11-17); no release past v1.3.1 with the CAP SDKs holding at 2.17.0.
- 2026-11-25 - Counters refreshed (18 open issues, the 2026-11-24 repository push landing on side branches with the default branch's latest commit still 2026-11-17); no release past v1.3.1.
- 2026-11-27 - Rotation re-verified, every cited URL re-fetched: the GitHub, PyPI, npm, dev.to, and HN URLs live, while the three cordum.io pages refused fetchers again (403 to plain and browser user agents), so the vendor-site, pricing, and CordClaw state stands as last read 2026-11-07; the release train moved to v1.3.2 (2026-11-26), a security patch for GHSA-j33m-mr27-pmw3: Edge evaluate passed client-supplied underscore-prefixed labels to the Safety Kernel, so a caller with jobs:write could forge delegation metadata when CORDUM_DELEGATION_POLICY_ENABLED is on (off by default, affecting 1.0.0 through 1.3.1), and the Edge policy mapper now drops every untrusted underscore-prefixed label as the gateway already does on job submit; the stale releases reference corrected; the counters refreshed (15 open issues, default-branch push 2026-11-26).
- 2026-12-03 - No release past v1.3.2; the default branch pushed 2026-12-01 with integration/next collection batches 9 through 11; the counters refreshed (17 open issues as of 2026-12-03).
- 2026-12-07 - No release past v1.3.2 and the default branch unchanged since the 2026-12-01 integration/next batch 11 commit (#609); the repository pushed 2026-12-06 off it, and the open counters moved to 18 issues and pull requests, 13 of them issues.
- 2026-12-12 - Full rotation re-verification: every cited URL re-fetched and live, with the three cordum.io pages serving again after the 2026-11-27 refusal and their facts re-read unchanged (the Community and Team tier caps identical, CordClaw still marking control-plane recording as in progress with result gating on the roadmap); the CAP SDKs moved to 2.19.0 on PyPI and npm (both 2026-11-29) after four months at 2.17.0; no release past v1.3.2 and the default branch unchanged since 2026-12-01; the open counters unchanged at 19 issues and pull requests, 13 of them issues (re-read 2026-12-12).
- 2026-12-17 - No release past v1.3.2; the default branch unchanged since the 2026-12-01 integration/next batch 11 commit (#609) with the repository pushed 2026-12-16 off it; the CAP SDK registries re-read holding at 2.19.0 on both PyPI and npm; the counters refreshed (22 open issues and pull requests, 13 of them issues and 9 of them pull requests).
- 2026-12-23 - Volatile refresh: the counters refreshed by type (13 open issues, 10 open pull requests as of 2026-12-23) with the default branch holding at the 2026-12-19 dev-dependency bump and the repository pushed 2026-12-22 off it.
- 2026-12-29 - Full rotation re-verification: every cited URL re-fetched, all live including the three cordum.io pages serving again, with the pricing caps re-read identical (Community at 3 workers, 3 concurrent jobs, 500 requests per second, a single approver per gate, and 7-day audit retention; Team at 25 workers, 2,000 requests per second, multi-approver gates) and the CordClaw page still marking control-plane recording as in progress; the CAP SDK registries re-read holding at 2.19.0 on both PyPI and npm; no release past v1.3.2 with the default branch holding at the 2026-12-19 dev-dependency bump and the counters unchanged by type (13 open issues, 10 open pull requests as of 2026-12-29); no drift.

## See also

- [Control Planes Feature Matrix](../control-planes-feature-matrix/index.md) - the category comparison this note joins
- [Agent Control](../agent-control/index.md) - the Apache-2.0 in-code decorator alternative
- [CrowdStrike Falcon Guardian](../crowdstrike-falcon-guardian/index.md) - the endpoint-anchored commercial counterpart
- [Model Context Protocol (MCP)](../../protocols/mcp/index.md) - the protocol whose server calls this gateway governs
- [An Agent Is Only as Safe as Its Worst Tool Call](../../../an-agent-is-only-as-safe-as-its-worst-tool-call/index.md) - the corpus argument for gating the call

## References

- https://github.com/cordum-io/cordum - README: quickstart, services, Edge path, feature table, CAP section, license terms <!-- preflight-license: unknown (the LICENSE file is Business Source License 1.1, change date 2029-01-01 to Apache-2.0, as Cautions states; GitHub asserts none) -->
- https://api.github.com/repos/cordum-io/cordum - stars, forks, issues, creation and push dates as of 2026-10-10
- https://cordum.io - product framing, the Edge-to-Platform adoption path, availability statements
- https://cordum.io/pricing - Community, Team, and Enterprise tiers with capacity caps
- https://cordum.io/cordclaw - the CordClaw OpenClaw adapter: hook points, five decision types, threat model, connected-mode status
- https://github.com/cordum-io/cap - the CAP protocol repository (Apache-2.0)
- https://api.github.com/repos/cordum-io/cordum/releases - v1.3.2, 2026-11-26, the latest tagged release
- https://pypi.org/pypi/cap-sdk-python/json - cap-sdk-python 2.19.0, re-read 2026-12-29 (2.17.0 was the upload of 2026-07-22 and held until the 2.19.0 publish of 2026-11-29)
- https://registry.npmjs.org/cap-sdk-node - cap-sdk-node 2.19.0, re-read 2026-12-29 (2.17.0 was the publish of 2026-07-22 and held until the 2.19.0 publish of 2026-11-29)
- https://news.ycombinator.com/item?id=49880505 - the 1-point, zero-comment Show HN, the thin-footprint signal
- https://dev.to/yaron_torgeman_104570d968/-mcp-vs-cap-why-your-ai-agents-need-both-protocols-3g4l - the founder's MCP-versus-CAP deep dive grounding the protocol layering
