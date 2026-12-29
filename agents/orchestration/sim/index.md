---
title: Sim
created: 2026-09-29
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, multi-agent, workflow, low-code]
readability: 3
audience_notes: >
  Teams choosing an open-source visual agent workflow builder after Flowise's death, who care about license and cloud costs.
  Assumes you know what n8n is and why this genre is crowded.
---

Sim is the Apache-2.0, YC X25-backed open-source workspace for building, deploying, and monitoring AI agent workflows on a visual canvas, self-hostable or consumed as cloud, pitched as the open n8n alternative.

**Sim is what Flowise could have been: a clean-Apache visual agent workflow builder with real launch momentum, now positioned to inherit the users that Flowise's archive stranded.**

## What it is

A collaborative workspace where agent systems are built visually on a canvas, through chat, or in code, with a knowledge base, tables, files, and block-by-block run logs (sim.ai, docs.sim.ai).
It is TypeScript, self-hosted via Docker or rented as Sim Cloud, built by the Sim Studio team out of Y Combinator X25 (Launch HN, 2025-05-21).
The repo sits at 29,812 stars with 3,853 forks, Apache-2.0, created 2025-01-05, and its description claims 100,000+ builders (GitHub API, as of 2026-10-13).

## Status

Active: last push 2026-12-01, releases v0.9.15 through v0.9.71 (2026-11-30), a train that opened with v0.9.15 through v0.9.25 from 2026-10-08 to 2026-10-16 plus v0.9.26 on 2026-10-17 (library templates and expanded Databricks API coverage), v0.9.27 on 2026-10-19 (a Harvest connection over a customer-owned API credential), v0.9.28 on 2026-10-20 (comparison-guide library entries naming Retool, Dust, and Flowise alternatives), and v0.9.29 through v0.9.31 on 2026-10-20 through 2026-10-22, with v0.9.32 following on 2026-10-23, v0.9.33 on 2026-10-25, and v0.9.34 on 2026-10-27 (expanded Tailscale API operations and a Trigger.dev token-sealing backfill task), with v0.9.35 and v0.9.36 on 2026-10-28 (library guides for drafting social-media posts and customer-onboarding agents) and v0.9.37 through v0.9.39 closing the month, v0.9.40 on 2026-11-01, v0.9.41 and v0.9.42 on 2026-11-03, v0.9.43 on 2026-11-04, v0.9.44 on 2026-11-05, v0.9.45 and v0.9.46 on 2026-11-06, v0.9.47 on 2026-11-07, v0.9.48 on 2026-11-08, then v0.9.49 through v0.9.54 daily through 2026-11-12 and v0.9.56 through v0.9.63 on 2026-11-13 through 2026-11-19 alongside near-daily helm-chart tags (v0.9.59 library guides on enterprise agent identity and audit trails, v0.9.60 GitLab group sources with per-project permissions, v0.9.62 Zapier-cost and governed-Workday library guides, v0.9.63 bounded chunked imports of large permission snapshots), then v0.9.65 and v0.9.66 on 2026-11-23 (GitHub API, as of 2026-11-24) and v0.9.67 on 2026-11-27, v0.9.68 and v0.9.69 on 2026-11-28, v0.9.70 on 2026-11-29, and v0.9.71 on 2026-11-30 (GitHub API, as of 2026-12-01), the newest run mostly library guides with a 1Password item-patch fix and a trial-reminder fix in v0.9.70, the newest five of the earlier run adding project-files public sharing and cross-owner transfers, scoped note-access authorization, and library guides.
As of 2026-12-14 the train stands at v0.9.80 (2026-12-14), the v0.9.7x line and v0.9.80 having run past the v0.9.71 recorded here, per the GitHub releases feed.
As of 2026-12-16 the train stands at v0.9.81 (2026-12-15), per the GitHub releases feed.
As of 2026-12-17 the train stands at v0.9.82 (2026-12-17), per the GitHub releases feed.
As of 2026-12-18 the train stands at v0.9.83 (2026-12-17, Glean content import, meeting recordings read and titled through the public API, Jev 1.16 and 1.14 providers, and per-member billing overrides), the default branch pushed 2026-12-18, per the GitHub releases feed.
v0.9.15 (October 8) added SSO administration and credential-sharing APIs, current frontier models, a Nebius Token Factory provider, and desktop background-executor chats bound to a device registry, and v0.9.16 (October 8) patched a sharp librsvg CVE and an MCP SDK OAuth issuer binding while adding GitHub MCP server library entries.
v0.9.17 (October 10) added a workspace changelog of releases, workflow tests as a workspace resource, expanded Shopify operations, and a Checkr integration (GitHub releases).
v0.9.18 (October 11) added library templates for HubSpot lead-enrichment and Pipedrive deal-follow-up agents, moved project membership to the workspace column, and shipped a performance pass (keyset table paging, non-blocking auth timestamp writes, concurrent Lucid page fetches) (GitHub releases).
v0.9.19 (October 12) published the Nebius model update in the workspace changelog and added library templates for Stripe billing and failed-payment agents, HubSpot lead-enrichment and Confluence guides, and an agent version-control and rollback checklist (GitHub releases).
v0.9.11 (October 2) tightened audit rules across console, helper, render-path, persist, and deployment-flag checks, v0.9.12 (October 3) added last-synced deployment comparison for forks and a You.com integration, v0.9.13 (October 4) added library templates while fixing webhook path-owner claims and hosted-key usage-limit enforcement, and v0.9.14 (October 5) preserved workflow identity in background confirmations and kept file lineage through binary exports and extraction.
Three HN launches mark the trajectory: 196 points for the first Show HN (2025-04-28), 55 points for the YC Launch HN (2025-05-21), and 240 points for "Sim, Apache-2.0 n8n alternative" (2025-12-11).
v0.9.65 (2026-11-23) added workflows and the workspace as code, replaced the Monaco editor and the diff view with Pierre's editor and diffs, turned MCP code mode on for every caller, widened computer use to calendar events, contacts, and reminders, and made Redis a hard requirement by removing the no-Redis fallbacks; v0.9.66 the same day fixed the PII concurrency settings (GitHub releases).
Pre-1.0 (v0.9.x) despite the scale, so the API surface is still moving.

As of 2026-12-09 Sim's release line stands at v0.9.76 (2026-12-09), per the GitHub releases feed.
As of 2026-12-19 the train stands at v0.9.85 (2026-12-18) past v0.9.84 (2026-12-18), with the default branch pushed 2026-12-18 (GitHub API), per the GitHub releases feed.
As of 2026-12-20 the repository reads pushed 2026-12-20 with main's head commit 2026-12-18 (side branches) with v0.9.85 (2026-12-18) still the latest release (GitHub API), per the GitHub releases feed.
As of 2026-12-22 the latest release is v0.9.88 (2026-12-22) after v0.9.87 (2026-12-21) and v0.9.86 (2026-12-20), per the GitHub releases feed.
As of 2026-12-23 the train stands at v0.9.90 (2026-12-23) past v0.9.88 and v0.9.89, per the GitHub releases feed.

As of 2026-12-29 the train stands at v0.9.92 (2026-12-28) past v0.9.91 (2026-12-23), per the GitHub releases feed.
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=simstudioai/sim&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=simstudioai/sim&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=simstudioai/sim&type=date&legend=top-left" />
</picture>

As of 2026-12-03 the train stands at v0.9.72 (2026-12-03, integration tool calls recorded through the v2 API and Sim MCP, quoting and replying to parts of a chat message, a Splunk HTTP Event Collector destination, first-class MiniMax and Qwen providers, and Sim and the mothership running in AWS GovCloud), per the GitHub releases feed.
As of 2026-12-05 the train stands at v0.9.74 (2026-12-05, credential groups with workflow connect links and connection requests, emails when two-factor settings change, and the model pages moved into the docs) after v0.9.73 (2026-12-03, read-only integration tool calls recorded in the audit log and a self-hosted Kubernetes sandbox provider), per the GitHub releases feed.
As of 2026-12-07 the latest release is v0.9.75 (2026-12-05, an authenticated self-check and a Helm test proving a self-hosted install works, with sim-setup update adopting a manually installed compose file).
As of 2026-12-10 the latest release is v0.9.79 (2026-12-10, the desktop app shipping on Windows and initial JS cut by lazy-loading off-first-paint surfaces) after v0.9.76 (2026-12-09, the advance the 2026-12-09 refresh recorded only in its Changes bullet), per the GitHub releases feed.

As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) with v0.9.91 (2026-12-23) the train head past v0.9.90 (2026-12-23), the v0.9.8x and v0.9.9x releases having run past the v0.9.79 last recorded here (GitHub API).

## Strengths

- **The license is genuinely clean**: Apache-2.0 with no SaaS-restriction fine print, which in this genre is now a differentiator after Flowise's restricted license and Dify's conditions.
- Building modes cover the spectrum: visual canvas for operators, chat for iteration, code for engineers.
- Fast, durable community growth: about 30k stars in 20 months with three HN launches above 55 points.
- Observability is productized (block-by-block logs, enterprise access control, SSO, SOC2 messaging for the paid tiers).

## Cautions

- Pre-1.0 software at v0.9.6: expect breaking changes on a project this young.
- The genre risk is unchanged: Flowise's shutdown note argued coding agents erode rigid visual workflows, and Sim sits in exactly that lane.
- Seat-based cloud pricing with credit metering will punish bursty experimentation the way most SaaS builders do.
- "100,000+ builders" is a repo-description claim I could not independently verify.

## Pricing

Free tier at $0 (1,000 one-time credits, one workspace, no teammate invites, no weekly refresh).
Pro at $25 per user per month (6,000 credits per month plus a 2,000-credit weekly refresh, three workspaces, 50 concurrent executions), Max at $100 per user per month (25,000 credits per month plus a 4,000-credit weekly refresh, unlimited workspaces, Sim Mailer, sandboxes, and Slack Connect).
SSO, SOC 2 compliance, self-hosting, and dedicated support sit on the custom Enterprise tier.
Annual billing saves 15 percent.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-29 | Free | observed at $0 with 1,000 one-time credits | https://sim.ai/pricing |
| 2026-09-29 | Pro | observed at $25 per user/month | https://sim.ai/pricing |
| 2026-09-29 | Max | observed at $100 per user/month | https://sim.ai/pricing |

## Compared to

- [Dify](../dify/index.md): the genre's giant; Sim wins on license cleanliness and building modes, Dify on ecosystem and enterprise depth.
- [Flowise](../flowise/index.md): the archived predecessor; Sim is the like-for-like replacement for its canvas builders.
- [AutoGPT](../autogpt/index.md): the category's other workflow platform; AutoGPT leans autonomous, Sim leans collaborative building.

## Bottom line

Recommended for teams that want a self-hostable visual agent workflow builder under a clean Apache-2.0 license and can live with pre-1.0 churn.
Not for coding-agent orchestration, and not for anyone needing long-term API stability guarantees today.

## Changes

- 2026-09-29 - Created when the deferred framework-tier pile from the 2026-09-27 triage resolved.
- 2026-09-30 - Recorded v0.9.6 (September 29, library templates and opt-in workflow fork sync) as the latest release.
- 2026-10-02 - Recorded v0.9.9 (October 1) as the new latest release and refreshed star, fork, and push counts.
- 2026-10-03 - Recorded v0.9.11 (October 2, stricter audit rules) and v0.9.12 (October 3, fork deployment comparison and a You.com integration) as the new latest releases.
- 2026-10-05 - Recorded v0.9.13 (October 4, library templates plus webhook path-owner and hosted-key usage-limit fixes) as the latest release.
- 2026-10-07 - Added the simstudioai/sim star history chart to the Status section.
- 2026-10-09 - Recorded v0.9.15 and v0.9.16 (both October 8, SSO administration and credential-sharing APIs, then a CVE and OAuth-issuer patch) as the new latest releases.
- 2026-10-11 - Corrected the plan details against the live pricing page (rendered this run after the 2026-10-10 client-shell record): Free is one workspace with no weekly refresh, and SSO, SOC 2, self-hosting, and dedicated support are Enterprise-only; recorded the Pro and Max weekly-refresh allowances.
- 2026-10-12 - Recorded v0.9.18 (October 11, library templates, workspace-column project membership, and a performance pass) as the new latest release.
- 2026-10-13 - Recorded v0.9.19 (October 12, the Nebius changelog publish and Stripe, HubSpot, Confluence, and version-control library templates) as the new latest release.
- 2026-10-20 - Recorded v0.9.27 (2026-10-19) and v0.9.28 (2026-10-20) on the release train.
- 2026-10-25 - Recorded v0.9.32 (2026-10-23) on the release train.
- 2026-11-01 - Rotation re-verification (every cited URL re-fetched live; the pricing page re-rendered unchanged); recorded v0.9.39 (2026-11-01) on the release train.
- 2026-11-04 - Recorded v0.9.42 (2026-11-03) as the latest release, the push date refreshed to 2026-11-04.
- 2026-11-06 - Volatile refresh: Recorded the release train reaching v0.9.44 (2026-11-05).
- 2026-11-13 - Volatile refresh: Recorded the release train reaching v0.9.56 (2026-11-13), the push date refreshed to 2026-11-13.
- 2026-11-15 - Volatile refresh: Recorded the release train reaching v0.9.58 (2026-11-15), the push date refreshed to 2026-11-15.
- 2026-11-17 - Recorded the release train reaching v0.9.61 (2026-11-17, GitLab group sources with per-project permissions), the push date refreshed to 2026-11-17.
- 2026-11-19 - Volatile refresh: recorded v0.9.62 (2026-11-18, Zapier-cost and governed-Workday library guides) and v0.9.63 (2026-11-19, bounded chunked imports of large permission snapshots), the push date refreshed to 2026-11-19.
- 2026-11-24 - Re-verified in rotation: every cited URL re-fetched live (repo API, releases, site, pricing page, docs, the three HN threads); recorded v0.9.65 and v0.9.66 (2026-11-23; workflows and workspace as code, Pierre's editor and diffs, MCP code mode for every caller, Redis now required with the no-Redis fallbacks removed, the PII concurrency fix), the Free, Pro, Max, and Enterprise prices unchanged, the push date refreshed to 2026-11-23.
- 2026-11-29 - Volatile refresh: the release range recorded to v0.9.70 (2026-11-29).
- 2026-12-01 - Volatile refresh: recorded v0.9.67 (2026-11-27) through v0.9.71 (2026-11-30) on the train and the push date to 2026-12-01.
- 2026-12-03 - Volatile refresh: recorded v0.9.72 (2026-12-03, audit recording for integration tool calls and the open-model providers) on the train.
- 2026-12-05 - Volatile refresh: recorded v0.9.73 (2026-12-03) and v0.9.74 (2026-12-05) on the train.
- 2026-12-07 - Volatile refresh: recorded Sim advancing to v0.9.75 (2026-12-05, authenticated self-check, Helm install test, sim-setup adopting a manual compose file).
- 2026-12-09 - Volatile refresh: recorded the release line advancing to v0.9.76 (2026-12-09).
- 2026-12-10 - Volatile refresh: recorded the train advancing to v0.9.79 (2026-12-10, the desktop app shipping on Windows) and repaired the Status prose the 2026-12-09 refresh left at v0.9.75.
- 2026-12-14 - Recorded the v0.9.80 release (2026-12-14).
- 2026-12-16 - Recorded the v0.9.81 release (2026-12-15).
- 2026-12-17 - Recorded the v0.9.82 release (2026-12-17).
- 2026-12-18 - Recorded the v0.9.83 release (2026-12-17), the push date to 2026-12-18.
- 2026-12-22 - Volatile refresh: recorded the train at v0.9.88 (2026-12-22).
- 2026-12-23 - Volatile refresh: recorded the train at v0.9.90 (2026-12-23).
- 2026-12-25 - Volatile refresh: recorded v0.9.91 (2026-12-23) as the train head with the push refreshed to 2026-12-25 (repo-level, GitHub API); the Status prose had lagged the cell's v0.9.90.

- 2026-12-29 - Volatile refresh: recorded the train moving to v0.9.92 (2026-12-28).

## See also

- [Flowise](../flowise/index.md) - the archived genre-mate whose users Sim can inherit
- [Dify](../dify/index.md) - the larger rival it will be evaluated against
- [AutoGPT](../autogpt/index.md) - the other surviving workflow platform in this category
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this column joins

## References

- https://api.github.com/repos/simstudioai/sim - GitHub API (200): 29,749 stars, 3,847 forks, Apache-2.0, pushed 2026-09-29, created 2025-01-05 (as of 2026-09-29)
- https://sim.ai - official site (200): workspace products (workflows, knowledge base, tables, logs, enterprise)
- https://sim.ai/pricing - pricing page (200): Free $0, Pro $25/user/month, Max $100/user/month, re-fetched unchanged 2026-11-24
- https://docs.sim.ai - official documentation, live (200)
- https://api.github.com/repos/simstudioai/sim/releases/latest - releases API (200): v0.9.5, published 2026-09-29 (re-fetched 2026-11-24 reading v0.9.66, published 2026-11-23)
- https://hn.algolia.com/api/v1/items/46234186 - "Sim, Apache-2.0 n8n alternative" thread (200): 240 points, 61 comments, 2025-12-11
- https://hn.algolia.com/api/v1/items/43823096 - first Show HN (200): 196 points, 58 comments, 2025-04-28
- https://hn.algolia.com/api/v1/items/44052766 - Launch HN: Sim Studio, YC X25 (200): 55 points, 32 comments, 2025-05-21
