---
title: OneCLI
created: 2026-08-30
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, security, sandboxing, teams]
readability: 3
audience_notes: >
  Engineers and security leads evaluating team-scale agent deployment who know what
  a sandbox, a credential gateway, and BYOC mean, and who have been burned by prompt-based permissions.
---

OneCLI is an open-source YC S26 agent harness for teams that gives every employee a sandboxed personal agent whose tool calls pass through a credential-injecting gateway, so no agent ever holds a real secret.

**OneCLI's bet is that enforcement belongs outside the model at the network layer, and after pivoting from vault to team harness it is the only entry in this section built for the security buyer first and the engineer second.**

## What it is

Apache-2.0, TypeScript core with Rust gateway heritage, self-hostable with a `git clone` plus pnpm quickstart or usable as hosted cloud.
It launched in March 2026 as a Rust credential vault for autonomous agents (Hermes, OpenClaw, NanoClaw), then pivoted to v2: one agent per employee, an isolated VM per agent, and one workspace-wide policy.
The gateway injects scoped credentials per request after authorization, so a stolen agent holds nothing worth stealing.
Team primitives include identity-provider provisioning, deterministic human-in-the-loop approvals in chat, Slack access, and audit logs.
The Launch HN title calls it an "OSS sandboxed agent harness for teams", and that framing is the product: the sandbox and gateway are the mechanism, the team is the customer.

## Status

Very active: v3.6.1 shipped December 31, 2026 (isolating the pinned undici fetch from concurrent requests, gateway activity counting bytes moving under TLS, and relayed writes flushed with stuck pipes closed), hours after v3.6.0 shipped December 31, 2026 (chat apps over MCP with approvals that do not hang and live requests, several accounts of one app connectable, Bitwarden access tokens, and clearer approvals), two days after v3.5.1 shipped December 23, 2026 (a fix cut stamping the actual ChatGPT account id into the Codex auth stub, #578), two days after v3.5.0 shipped December 21, 2026 (agent sign-up, secret manager keys, Claude key failover, and git and gh through the gateway, #700), six days after v3.4.0 shipped December 13, 2026, dropping the recent sign-in check, refusing BETTER_AUTH_SECRETS, upgrading old databases through 3.1.0 and from before the migration history, signing in with AUTH_SECRET alone, refreshing expiring GitHub user tokens, and upgrading better-auth to 1.7.30 to clear its four advisories (#681, #683, #685, #688), one day after v3.3.1 shipped December 12, 2026, revoking unclaimed sign-ins, scoping machine cursors, finishing the devices rollout, and updating dependencies (#678), one day after v3.3.0 shipped December 11, 2026, removing the devices and machines surfaces, the vault Access page, and access requests (#675), one day after v3.2.0 shipped December 10, 2026 (agent sessions and services replacing agents and items, with identities and post-quantum TLS, #670), two days after v3.1.0 shipped December 4, 2026 (vault images, auth.md for agents, and request details in Activity), two days after v3.0.0 shipped December 2, 2026, a major that replaces workspaces and per-agent grants with vaults (API keys, LLM keys, and connected apps in a vault that every agent on it shares under per-item permissions of Always allow, Needs approval, or Never, with organization-wide block, approval, and rate-limit rules, a documented `/v2` API, and Apache-2.0 only with no CLA; it breaks old credentials, so the upgrade guide asks for a restored database snapshot first), after v2.20.0 shipped November 9, 2026 with a Settings modal, DM threads, Slack reactions, smooth chat streaming, and browser dialogs, after v2.19.0 shipped November 5, 2026 with context sizing, Approve similar, explicit refusals, read-only home restarts, and faster wakes, after v2.18.0 shipped November 3, 2026 with Bitbucket Cloud, schedule checks, agents sending files and posting into threads, and Codex logins, after v2.17.0 shipped October 31, 2026 with PostgreSQL through the gateway, new Zendesk and HeyReach integrations, and readable approval cards, hours after v2.16.0 shipped October 22, 2026 with agent-managed webhooks, owner alerts when a channel reply fails, and image previews in chat, a day after v2.15.0 added a GitHub skill library, browser steps, private preview links, custom connections, and a multi-replica runner, following v2.14.0 on October 14 with missing-OAuth-permission warnings, Drive "Shared with me", and Slack on Kubernetes, hours after v2.13.0 the same day (send now, live replies, workspace timezone, a desktop browser surface, and shared connections), following v2.12.0 on October 9 with a tunnel lane for browsers, Runs, and Network tabs in the Activity view, one day after the v2.11 series (v2.11.0 added a Helm chart for Kubernetes self-hosting, agent webhooks, and evals with run history, with two same-day publish-pipeline patches), one day after v2.10.0 (a Pylon integration, setup-guide links on every connect surface, and a two-image agent sandbox), one day after the v2.8.0/v2.9.0 pair (v2.8.0 added Google Drive folder permissions, Navan and Timeless apps, grouped Slack approvals, OAuth refresh hardening, and an egress guard; v2.9.0 added the Circleback integration, Navan paste cleaning, and agent API-docs hints), following v2.7.0 on October 3 and a v2.3-2.4 series five months ago, with v2.5.0 on September 3 and v2.6.0 five days after it.
3,571 stars and 253 forks as of 2026-10-15, on a repository created March 8, 2026.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=onecli/onecli&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=onecli/onecli&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=onecli/onecli&type=date&legend=top-left" />
</picture>

Three Hacker News threads of record: 161 points for the vault (March 12), 110 for the credential gateway (July 23), and 88 for the YC launch (August 19).
YC S26, founded by Jonathan Fishner (CEO) and Guy Ben Aharon (CTO); the company page showed no city on 2026-12-01.
In its vault era it was adopted by NanoClaw, per the NanoClaw note in this section.

## Strengths

- **The security model is architectural, not prompt-based**: credentials injected per request, rules enforced at the gateway, rate limits on runaway agents, approvals before sensitive actions.
- Team primitives nobody else in this section ships: IdP integration, per-employee agents, one policy surface, shared connections granted without ever being handed over.
- Genuinely open (Apache-2.0) with a documented community-edition self-host path, not just an open-core sticker.

## Cautions

- The coding-harness layer inside is deliberately thin; if you want a tunable local agent, this manages who may do what, not how well code gets written.
- The platform is six months old and the API moved from vault to team harness inside that window, so integration code will churn.
- 124 open issues and pull requests as of 2026-12-18.
- The pricing model moved twice inside the product's first year: the seats-and-BYOC ladder (Team $149, Scale $499) that the 2026-11-14 re-verification still read was replaced by request-credit tiers with seats free on every plan, so any integration keyed to the old plan fields needs re-checking.

## Pricing

Free at $0 with 5,000 request credits a month (requests stop at the limit, blocked requests free, seats free on every plan).
Developer is $20/month with 50,000 credits, then $3 per 5,000.
Pro is $90/month with 250,000 credits, then $2 per 5,000.
Enterprise is custom, with volume pricing, SSO, and a contract.
Self-hosting from source remains free and open source (the Apache-2.0 core), per the pricing page's own-hosts section.
The Pro plan's monthly credit allowance reads 250,000 as of 2026-12-18; it read 500,000 through the 2026-12-10 re-read, with the $90 plan price unchanged.
All as of 2026-11-20, when the live pricing page replaced the earlier seats-and-BYOC ladder (Free $0 with $5 AI credits and 500 calls/month, Team $149 BYOC or $499 hosted, Scale $499/$1,999, extra seats $49/$199, recorded through the 2026-11-14 re-verification) with the request-credit ladder above; the BYOC and hosted-model surcharges no longer appear on the page.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-13 | All tiers | Baseline: Free $0 ($5 AI credits, 500 calls/mo, 3 seats), Team $149/mo BYOC or $499 with hosted models, Scale $499/$1,999, extra seats $49/$199 per user/mo, Enterprise custom. | [onecli.sh/pricing](https://onecli.sh/pricing) |
| 2026-11-20 | All tiers | The pricing page replaced the seats-and-BYOC ladder with request-credit tiers: Free $0 (5,000 credits/month), Developer $20 (50,000, then $3 per 5,000), Pro $90 (500,000, then $2 per 5,000), Enterprise custom, with seats and blocked requests free on every plan and the BYOC and hosted-model surcharges gone. | [onecli.sh/pricing](https://onecli.sh/pricing) |
| 2026-12-18 | Pro | Monthly credits 500,000 -> 250,000 at the unchanged $90 plan price, then $2 per 5,000; read on the live page after the 2026-12-10 re-read still showed 500,000. | [onecli.sh/pricing](https://onecli.sh/pricing) |

## Compared to

- [NanoClaw](../../assistant-runtimes/nanoclaw/index.md): the personal multi-agent runtime that adopted OneCLI's vault; NanoClaw serves one operator, OneCLI v2 serves the whole org.
- [Conductor](../../orchestration/conductor/index.md): team-scale parallel agent work without a credential gateway; pick Conductor for shipping velocity, OneCLI for least privilege.
- [Agent Sandbox](../../sandboxing/agent-sandbox/index.md): the isolation concepts OneCLI productizes into a managed platform.

## Bottom line

**Recommended for security-conscious teams deploying shared agents against company tools (GitHub, Gmail, Notion, CRM), especially with a self-host requirement.**
Not for solo engineers who want a coding harness, and not for anyone allergic to per-seat SaaS.
I think the prompt-based permission systems across every other harness in this section are security theater, and OneCLI is the only entry whose answer still works when the model is wrong.

## Changes

- 2026-08-30 - Created when the candidate-resolution run accepted it into Harnesses as the per-request credential-injection team harness.
- 2026-09-02 - Recorded the restructured hosted tiers that arrived with v2.4.0.
- 2026-09-16 - Refreshed repository counters (3,485 stars, 151 open issues and pull requests); pricing tiers re-verified unchanged.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-10-04 - Recorded the v2.7.0 release (October 3), which added Salesforce and new app integrations, readable approval cards, send_file, and agent-to-agent messaging, and refreshed repository scale; pricing re-verified unchanged.
- 2026-10-07 - Added the onecli/onecli star history chart to the Status section.
- 2026-10-07 - Recorded the v2.8.0 and v2.9.0 releases (both October 6), which added Google Drive folder permissions, Navan and Timeless apps, grouped Slack approvals, OAuth refresh hardening, an egress guard, the Circleback integration, Navan paste cleaning, and agent API-docs hints, and refreshed repository counters.
- 2026-10-08 - Recorded the v2.10.0 release (October 7), which added a Pylon integration, setup-guide links on every connect surface, and a two-image agent sandbox, and refreshed repository counters.
- 2026-10-09 - Recorded the v2.11 series (October 8): v2.11.0 added a Helm chart for Kubernetes self-hosting, agent webhooks, and evals with run history, with two same-day publish-pipeline patches, and refreshed repository counters.
- 2026-10-10 - Recorded the v2.12.0 release (published October 9), which opened a tunnel lane for browsers, Runs, and Network tabs in the Activity view.
- 2026-10-17 - Recorded the v2.13.0 and v2.14.0 releases (both October 14): send-now prompts with live replies, workspace timezone, a desktop browser surface, and shared connections (v2.13.0), then missing-OAuth-permission warnings, Drive "Shared with me", and Slack on Kubernetes (v2.14.0).
- 2026-10-25 - Recorded the v2.15.0 (October 21, GitHub skill library, browser steps, private preview links, custom connections, multi-replica runner) and v2.16.0 (October 22, agent-managed webhooks, failed-channel-reply owner alerts, chat image previews) releases.
- 2026-10-31 - Rotation re-verification, every cited reference live: the release train still tops out at v2.16.0 (October 22) and all pricing tiers re-verified unchanged against the live page.
- 2026-11-01 - Recorded the v2.17.0 release (published October 31, hours after the rotation pass): PostgreSQL through the gateway, Zendesk and HeyReach integrations, and readable approval cards.
- 2026-11-04 - Recorded the v2.18.0 release (published November 3): Bitbucket Cloud, schedule checks, agents sending files and posting into threads, and Codex logins.
- 2026-11-06 - Recorded the v2.19.0 release (published November 5): context sizing, Approve similar, honest refusals, read-only home restarts, and faster wakes.
- 2026-11-14 - Rotation re-verification, re-fetching every cited reference (all live) and all pricing tiers re-verified unchanged against the live page: appended the Changes bullet for the v2.20.0 release (November 9, Settings modal, DM threads, Slack reactions, smooth chat streaming, and browser dialogs) that the Status prose already carried.
- 2026-11-20 - Rotation re-verification, re-fetching every cited reference (all live, the three HN thread points unchanged at 88, 161, and 110): caught the pricing restructure that landed between the 2026-11-14 re-verification and this fetch, the live page replacing the seats-and-BYOC ladder with request-credit tiers (Free $0 with 5,000 credits, Developer $20 with 50,000, Pro $90 with 500,000, Enterprise custom, seats and blocked requests free on every plan); Pricing rewritten, the pricing caution updated, and the matching Price history row appended, against the live pricing page.
- 2026-12-01 - Rotation re-verification, re-fetching every cited reference (all live): v2.20.0 (published November 9) remains the newest release with no push since 2026-11-09.
- 2026-12-01 - Dropped the San Francisco location from the YC line, which the company page no longer displays.
- 2026-12-03 - Recorded v3.0.0 (published December 2): OneCLI 3.0 replaces workspaces and per-agent grants with vaults holding secrets and connected apps that connected agents share under per-item permissions, adds organization-wide rules and a documented `/v2` API, moves every file to Apache-2.0 with no CLA, and breaks old credentials, against the GitHub releases API; refreshed the push date to 2026-12-02.
- 2026-12-05 - Recorded v3.1.0 (published December 4): vault images, auth.md for agents, and request details in Activity, two days after the 3.0 major, against the GitHub releases API.

- 2026-12-10 - Rotation re-verification, re-fetching every cited reference (all live): the release cadence re-read to v3.1.0 (published December 4), matching Status, with the releases Reference annotation updated from its stale v2.20.0 stamp, and the pricing ladder re-read unchanged on the pricing page (Free $0/5,000, Developer $20/50,000, Pro $90).

- 2026-12-11 - Recorded the v3.2.0 release (published December 10; the default branch pushed 2026-12-10): agent sessions and services replace agents and items, with identities and post-quantum TLS (#670), against the GitHub releases API.
- 2026-12-12 - Recorded the v3.3.0 release (published December 11): the devices and machines surfaces, the vault Access page, and access requests removed (#675), against the GitHub releases API.
- 2026-12-13 - Recorded the v3.3.1 release (published December 12): unclaimed sign-ins revoked, machine cursors scoped, the devices rollout finished, and dependencies updated (#678), against the GitHub releases API.
- 2026-12-14 - Recorded the v3.4.0 release (published December 13): the recent sign-in check dropped, BETTER_AUTH_SECRETS refused, old databases upgraded through 3.1.0 and from before the migration history, sign-in with AUTH_SECRET alone, expiring GitHub user tokens refreshed, and better-auth upgraded to 1.7.30 clearing its four advisories, against the GitHub releases API.
- 2026-12-18 - Rotation re-verification, re-fetching every cited reference (all live; the light chart variant answered 403 while the dark variant answered 200 the same minute, transient): v3.4.0 (published December 13) still the newest release with the repository pushed 2026-12-14 (GitHub API), the three HN threads still at 88, 161, and 110 points, open issues re-read 124 (as of 2026-12-18), and the pricing page's Pro plan now reading 250,000 monthly credits against the 500,000 recorded through 2026-12-10, the $90 price and the other tiers unchanged, with the matching Price history row appended and the releases reference annotation swept to v3.4.0, against the GitHub API and the live pricing page.
- 2026-12-22 - Recorded the v3.5.0 release (published December 21): agent sign-up, secret manager keys, Claude key failover, and git and gh through the gateway (#700), with the repository pushed 2026-12-21 (GitHub API) and the releases reference annotation swept to v3.5.0, against the GitHub releases API.
- 2026-12-25 - Recorded the v3.5.1 release (published December 23, a fix cut stamping the actual ChatGPT account id into the Codex auth stub, #578), with the repository pushed 2026-12-24 (GitHub API) and the releases reference annotation swept to v3.5.1, against the GitHub releases API.
- 2026-12-29 - Rotation re-verification, re-fetching every cited reference (all live; the three HN threads re-read at 88, 161, and 110 points): v3.5.1 (published December 23) still the newest release with the repository pushed 2026-12-24 (GitHub API), and the pricing ladder re-read unchanged on the live page (Free $0 with 5,000 credits, Developer $20 with 50,000, Pro $90 with 250,000), against the GitHub API and the fetched pages.
- 2027-01-01 - Recorded the v3.6.0 release (published December 31: chat apps over MCP with approvals that do not hang and live requests, several accounts of one app connected, Bitwarden access tokens, and clearer approvals) and the v3.6.1 release (published December 31: the pinned undici fetch isolated from concurrent requests, gateway activity counting TLS bytes, and relayed writes flushed with stuck pipes closed), sweeping the Status head from v3.5.1, with the repository pushed 2026-12-31 (GitHub API), against the GitHub releases API.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the harness layer this team platform extends
- [NanoClaw](../../assistant-runtimes/nanoclaw/index.md) - the adopter of its earlier vault
- [Agent Sandbox](../../sandboxing/agent-sandbox/index.md) - the isolation concepts it productizes
- [Sandboxing Feature Matrix](../../sandboxing/sandboxing-feature-matrix/index.md) - the sandboxing treatment across the section
- [Conductor](../../orchestration/conductor/index.md) - team-scale agents without the gateway

## References

- https://github.com/onecli/onecli - repository state, license, stars, and v2 pivot story as of 2026-10-11
- https://github.com/onecli/onecli/releases - release cadence through v3.6.1 on December 31, 2026 (verified via the GitHub API, re-checked 2027-01-01)
- https://onecli.sh - product positioning, gateway model, and free tier as of 2026-09-22
- https://onecli.sh/pricing - the request-credit ladder (Free $0/5,000, Developer $20/50,000, Pro $90/250,000, Enterprise custom, seats and blocked requests free) as of 2026-12-18 for Pro, replacing the seats-and-BYOC ladder recorded through 2026-11-14
- https://onecli.sh/docs - architecture: sandbox, gateway, policy, self-hosting
- https://www.ycombinator.com/companies/onecli - YC S26 batch, founders, and launch description
- https://news.ycombinator.com/item?id=49363710 - 88-point Launch HN, August 19, 2026
- https://news.ycombinator.com/item?id=47353558 - 161-point vault-era thread, March 12, 2026
- https://news.ycombinator.com/item?id=49023427 - 110-point credential-gateway thread, July 23, 2026
