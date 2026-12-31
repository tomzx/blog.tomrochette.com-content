---
title: Kortix
created: 2026-11-24
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, orchestration, multi-agent, agent-platform, event-driven, elastic-license]
readability: 3
audience_notes: >
  Engineers and team leads evaluating a self-hostable agent platform for always-on company agents, who
  already know what an agent harness, a webhook trigger, and a Docker Compose deployment are, and who need
  to weigh a non-OSI license and vendor-authored evidence against a 20k-star repository.
---

Kortix CompanyOS is the open-source agent platform from Kortix AI that runs always-on agents on their own cloud computers, started by schedules, webhooks, and messages, with one router agent handing work to swarms of custom agents defined as files in a git repository.

**Its bet is that a company's agents, skills, rules, and connectors should live in one repository as code, while the platform supplies what a single chat session cannot: event triggers, per-session computers that sleep and wake, and a person-approved change request before anything reaches main.**

## What it is

Kortix calls CompanyOS "the cloud-native agent harness for companies", and the repository description calls it "the open-source operating system for your company".
You write custom agents on pi, an open-source agent harness, and declare each with its prompt, model, permissions, skills, tools, and connectors as files in one git repository, so a `kortix.yaml` plus an agents tree is what you review and ship through the `kortix` CLI.
Every session runs on its own cloud computer that sleeps 15 to 20 minutes after the last turn and wakes on the next message or event with its history, and state lives in the repository, in Drive (the shared folders and company memory), in the session's workspace, and in the session record.
Triggers start agents from schedules, signed webhooks, connector events, App events, and merged change requests, with a filter in code that drops noise before any model runs.
You talk to one built-in agent, My Kortix, which hands writing, research, code, and app work to the agent built for it in a session of its own and reports back, and sessions hand work to each other in background swarms that the README says scale to "thousands of agents in parallel on one config".
An Outcome pairs a goal with a definition of done, and a separate verifier session that did none of the work decides whether each criterion passed.
Agents reach more than 3,000 apps through connectors plus MCP, OpenAPI, GraphQL, and raw HTTP, and people reach the agents from web, desktop, and mobile apps, the terminal, Slack, Microsoft Teams, and email.
The stack is TypeScript with a `dev` default branch, the license is Elastic License 2.0, and Kortix AI Corp was founded by Marko Kraemer and Domenico Gagliardi.

## Status

Active and shipping several releases a week on a 0.16.x train: v0.16.5 on 2026-11-25 (agents signing in to websites with a login the person fills in and the sandbox browser types, dictation on web, desktop, and mobile billed per second of audio in credits, artifact folders, stateless sandboxes the default on every deployment, and Kortix in Chrome and Network-Enforced Secrets on in every workspace) after v0.16.4 on 2026-11-22 (Kortix in Chrome public on the Chrome Web Store, configuration commits naming their author) after v0.16.2 (2026-11-20), v0.16.1 (2026-11-19), and v0.16.0 (2026-11-18), with the default branch pushed 2026-11-27 (GitHub API, as of 2026-11-25).
As of 2026-12-15 the train stands at v0.18.15 (2026-12-15), per the GitHub releases feed.
As of 2026-12-16 the train stands at v0.18.16 (2026-12-16), per the GitHub releases feed.
As of 2026-12-17 the train stands at v0.18.17 (2026-12-17), per the GitHub releases feed.
  As of 2026-12-14 the train stands at v0.18.13 (2026-12-14), the 0.18.x line having run past the v0.18.8 recorded here, per the GitHub releases feed.
As of 2026-12-13 the train stands at v0.18.8 (2026-12-13, paid-plan upgrade during a free trial, the trial credits shown apart from the plan monthly credits), per the GitHub releases feed.
As of 2026-12-01 v0.16.9 (2026-12-01, custom model providers holding up to 500 models with `--import-models` reading the endpoint's own model list) after v0.16.8 (2026-11-30, Environments: `kortix.yaml` describing the machine each agent works on in one place) are the latest releases, and the default branch's unreleased batch reads: Kimi never the default model unless someone picks it and a failed request never falling back to it, agents never picking a stronger model for a hand-off on their own, and the working run of steps opening while it works (GitHub API).
As of 2026-12-12 the train has run to v0.18.7 (2026-12-11, one file browser across files, users, drives, and repos, with session cloud computers resizable through the CLI, SDK, or API), the 0.17.x and 0.18.x releases having run past the v0.16.9 last recorded here, per the GitHub releases feed.
As of 2026-12-03 v0.16.10 (2026-12-02, `@` and `+` mentions of files, agents, and connectors in the composer, voice dictation across the whole composer row, agent questions as short cards answerable in chat, and delivery failures notified to workspace managers) is the latest release, per the GitHub releases feed; the list's top entry is the mutable dev-latest build first published 2026-05-31.
As of 2026-12-05 the train has left 0.16.x, with v0.16.12 (2026-12-03) landing after v0.16.10 and then v0.17.0 (2026-12-04, Kortix Bot teammates with one shared chat per bot in early access, every trigger recast as an event with its own Events page, and one library for apps and artifacts) and v0.17.1 (2026-12-05, a managed workspace repository movable to your own GitHub, GitLab, or Bitbucket account with its history, reverting a merged change request, and spend shown per member and model), per the GitHub releases feed.
As of 2026-12-07 the latest release is v0.18.1 (2026-12-06, a security fix letting the master key rotate without losing stored credentials, tokens, session secret handles, or running Apps).
As of 2026-12-10 the train stands at v0.18.3 (2026-12-10, connectors per agent: the Connectors settings list every connector the workspace added, with its accounts, tools, the agents that have access, and status) after v0.18.2 (2026-12-07), per the GitHub releases feed; the matrix cell carried v0.18.2 while this prose still ended at v0.18.1, and this line repairs the lag.
The repository was created 2024-10-05 and stands at 20,789 stars with 3,477 forks and 80 open issues as of 2026-11-24.
Its top contributor is the founder's account at 8,756 commits, beside an `agent-kortix` account at 2,403 and one other person above 3,000 (GitHub API, as of 2026-12-05).
**The identity is two pivots old in eighteen months: it launched in April 2025 as Suna, a generalist open-source agent, and became Kortix CompanyOS through pull request #11093, merged 2026-10-29.**
The old `kortix-ai/suna` path now resolves to the CompanyOS repository.
An earlier rebrand to "the open-source AI Operating System" landed on 2026-10-04 and was reverted the same day, per the v0.13.51 release notes.
The v0.14.0 release of 2026-10-16 replaced per-seat plans with one credits plan and made Enterprise a feature layer, so the commercial model moved twice in the same month as the name.
The independent record is thin: Hacker News carries six stories naming it, none above 4 points (Suna's 2025-04-22 submission, a 2025-05-22 Show HN at 1 point, a company post of 2025-05-27 and a job ad of 2025-06-21 at 1 point each, a 2025-06-29 post at 4 points, and a 2-point "Kortix" story on 2026-07-08), the 2025-11-18 relaunch announcement is a company press release carried on Yahoo Finance, and the rest is directory listings.

As of 2026-12-09 Kortix's release line stands at v0.18.2 (2026-12-07), per the GitHub releases feed.
As of 2026-12-19 the train stands at v0.18.19 (2026-12-18) past v0.18.18 (2026-12-18), with the default branch pushed 2026-12-19 (GitHub API), per the GitHub releases feed.
As of 2026-12-20 the train stands at v0.18.21 (2026-12-20), having run past the v0.18.19 last recorded here, with the default branch pushed 2026-12-20 (GitHub API), per the GitHub releases feed.
As of 2026-12-22 the train stands at v0.18.24 (2026-12-22), per the GitHub releases feed.
As of 2026-12-23 the train stands at v0.18.26 (2026-12-22) past v0.18.24 and v0.18.25 (both 2026-12-22), per the GitHub releases feed.

As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) with v0.18.28 (2026-12-24) the train head past v0.18.26 (GitHub API).
As of 2026-12-26 the train head reads v0.18.29 (2026-12-26) (GitHub API).
As of 2026-12-30 the train stands at v0.18.32 (2026-12-29) past v0.18.31 (2026-12-29) and v0.18.29 (2026-12-26), per the GitHub releases feed.
As of 2026-12-31 the train stands at v0.18.33 (2026-12-30) past v0.18.32 (2026-12-29), with the repository pushed 2026-12-31 (repo-level) (GitHub releases feed).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=kortix-ai/CompanyOS&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=kortix-ai/CompanyOS&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=kortix-ai/CompanyOS&type=date&legend=top-left" />
</picture>

## Strengths

- **The session model separates compute from state**: an agent sleeps at no compute cost, wakes on an event with its full history, and continues in a fresh context by searching its own record when one fills, instead of running on a summary.
- Company as code is literal: agents, skills, rules, and connectors are versioned files you review like software, and `kortix init` and `kortix ship` treat the whole repository as one deployable.
- Changes land through a change request a person approves, with merge deny-by-default for agents, and an Outcome's verifier is a separate session, so an agent cannot mark its own goal done.
- Self-hosting runs the same images as the managed cloud from one Docker Compose stack in your own cloud account, VPC, or on-prem network.

## Cautions

- **Elastic License 2.0 is not an open-source license**: you may not provide the software to third parties as a hosted or managed service, and you may not circumvent its license-key functionality, so "open source" is the vendor's wording and GitHub reports NOASSERTION.
- The white-label route has a condition: it lifts the hosted-service limit only if Platinum is your exclusive compute provider.
- A self-hosted install is not a disconnected one, because agent sandboxes run on the provider you configure (Platinum by default) and the stack pulls its images from Docker Hub.
- The evidence is the vendor's: the parallel-scale claim, the case studies, and the SOC 2 Type I line all come from Kortix's own README, and the one third-party assessment I found notes that approval rules are off until you set them and that it has not tested the product.
- Expect positioning and pricing to move again, after Suna, the reverted operating-system rebrand, CompanyOS, and the per-seat to credits switch all landed inside eighteen months.
- The next pivot is already bannered on kortix.com ("New: Loopmaxxing. Add a software factory to your repo with 1 prompt"): a sibling pitch whose open piece is a reference-loop template to read and adapt (kortix-ai/software-factory, 2 stars and no license file as of 2026-12-05) that still calls Kortix open source at the retired kortix-ai/suna address.

## Pricing

As of 2026-12-13 the cloud product offers a card-required 7-day free trial (500 credits across the 7 days, then $50 a month on Credits, cancel in Billing before day 7 and pay nothing), the Credits plan, and Enterprise; the Free plan that gave 500 credits a month with no card is gone from the page (it stood through the 2026-12-03 read).
The Credits plan runs from $50 a month (5,000 credits) to $10,000 a month (1,300,000 credits) at 100 credits per dollar for the first tier, with bigger tiers buying more credits per dollar (the FAQ names a 5 percent step from $100 a month rising to 30 percent from $7,500, and the slider shows a 10 percent bonus at $200 a month, about 2,010 hours), where the range's top was $50,000 a month (5,000,000 credits) on 2026-11-24 and the default 2 vCPU, 4 GB, 20 GB agent computer uses about 11 credits an hour; members are unlimited, unused credits roll over one month, and top-ups never expire.
Model usage is billed separately: your own API keys are free for the first $1,000 a month and then carry a 5 percent fee paid from credits, and Kortix-managed models (DeepSeek, GLM) cost the provider's base price plus a 5.5 percent platform fee.
Enterprise is custom-priced and adds SAML SSO, SCIM directory sync, advanced RBAC, audit logs, Cloud, VPC, or on-prem deployment, an SLA, and a DPA.
Self-hosting carries no fee to Kortix; you pay the sandbox compute provider and the model provider.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-16 | Credits | per-seat plans retired for one credits plan from $50 a month with top-up bonuses and a 5.5 percent model fee; existing plans converted to credits at the same monthly price (v0.14.0) | https://kortix.com/changelog/releases/page/4 |
| 2026-11-24 | Free, Credits, Enterprise | baseline: Free $0 with 500 credits a month on the first workspace; Credits $50 to $50,000 a month at 100 credits per dollar; Enterprise custom | https://kortix.com/pricing |
| 2026-12-03 | Credits | top tier cut from $50,000 a month (5,000,000 credits) to $10,000 a month (1,300,000 credits), with bonus credits on bigger tiers (a 5 percent step per the FAQ, 10 percent at $200 a month) | https://kortix.com/pricing |
| 2026-12-13 | Free, Credits | the Free plan's no-card 500 monthly credits replaced by a card-required 7-day free trial of 500 credits, after which Credits starts at $50 a month | https://kortix.com/pricing |

## Compared to

**[Dify](../dify/index.md)** is the platform-tier precedent: a visual workflow and RAG builder under a modified Apache license, where Kortix sells always-on event-driven agents on per-session computers and keeps its license further from open source.
**[AutoGPT](../autogpt/index.md)** is the other autonomous-agent platform that grew a hosted tier; AutoGPT pairs a block-based builder with a marketplace, Kortix pairs a router agent with swarms of repository-defined agents.
**[Omnara](../omnara/index.md)** is the open-source control plane that turns agents into YAML configs supervised from dashboard, phone, and Slack; it leaves compute to your machine pools, where Kortix sells the computers.
Choose Kortix for event-triggered company agents on per-session cloud computers, Dify for visual business-app workflows under a friendlier license, and Omnara for a control plane over machines you already run.

## Bottom line

Recommended for teams that want always-on, event-triggered agents with company memory in a repository they own, and that can accept a non-OSI license, vendor-backed compute, and vendor-authored evidence.
Not for anyone who needs to offer it as a hosted service, to run it disconnected from Platinum and Docker Hub, or to cite an independent measurement before adopting.

## Changes

- 2026-11-24 - Created, landing the admission the cross-category scan routed to orchestration on 2026-11-12 on the platform-tier Dify precedent.
- 2026-11-25 - Volatile refresh: recorded v0.16.5 (2026-11-25, website logins for agents, dictation billed per second of audio in credits, artifact folders, stateless sandboxes the default on every deployment) on the 0.16.x train, the push date refreshed to 2026-11-25.
- 2026-11-27 - Volatile refresh: the push date refreshed to 2026-11-27, v0.16.5 still the latest release; main's unreleased batch recorded (a kortixd automation names its agent and goes live only after its test, a no-clobber portable static copy in the release path, nightly contract lane repairs).
- 2026-11-29 - Volatile refresh: recorded v0.16.6 (2026-11-27) and v0.16.7 (2026-11-28) as the latest releases.
- 2026-12-01 - Volatile refresh: recorded v0.16.8 (2026-11-30, Environments in kortix.yaml) and v0.16.9 (2026-12-01, 500-model custom providers) as the latest releases and the default branch's batch past them.
- 2026-12-03 - Volatile refresh: recorded v0.16.10 (2026-12-02, chat mentions and simpler agent questions) as the latest release.
- 2026-12-03 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the pricing page's Credits range now ends at $10,000 a month (1,300,000 credits) with bonus credits on bigger tiers, cut from $50,000 (5,000,000 credits) on 2026-11-24, recorded in Pricing, Price history, and the matrix price cell.
- 2026-12-05 - Volatile refresh: recorded v0.16.12 (2026-12-03) and the 0.17.x train's v0.17.0 (2026-12-04, Kortix Bot teammates and event triggers) and v0.17.1 (2026-12-05); the matrix status cell moved to the 0.17.x train.
- 2026-12-05 - Rotation re-verified: every cited URL live (the api.github.com citations through `gh api`); the pricing page re-read and unchanged since 2026-12-03 apart from the FAQ's bonus schedule now recorded in full (5 percent from $100 a month rising to 30 percent from $7,500); the Hacker News query re-read at six stories naming Suna or Kortix once a company post and a job ad are counted, none above 4 points; the Yahoo Finance release and the directory listing standing.
- 2026-12-05 - Rotation depth re-read of the pages the morning pass checked for liveness only: the changelog pages shifted as the release history grew, so the v0.14.0 notes (2026-10-16: one credits plan, Enterprise as a feature layer, trials gone) now sit on page 5 above the v0.13.51 notes and page 4 holds v0.14.4 to v0.14.14; the Outcomes guide now states goals are experimental and off by default under a Workspace feature flag; the security page states SOC 2 Type I with no other certification and carries a banner for Loopmaxxing, a vendor software factory; the contributor counts moved to 8,756 and 2,403; PR 11093 stands merged 2026-10-29.
- 2026-12-05 - Recorded the vendor's Loopmaxxing banner on kortix.com and its reference-loop template (kortix-ai/software-factory, 2 stars, no license file) as a Cautions line.
- 2026-12-07 - Volatile refresh: recorded Kortix advancing to v0.18.1 (2026-12-06, master key rotation without losing stored credentials, tokens, session secret handles, or running Apps).
- 2026-12-09 - Volatile refresh: recorded the release line advancing to v0.18.2 (2026-12-07).
- 2026-12-09 - Pricing re-read per the coordinator handoff: the plans stand as cut on 2026-12-03 (Free 500 credits, Credits $50 to $10,000 a month with bonus credits on bigger tiers, Enterprise custom), and the matrix price cell's as-of moved to 2026-12-09 from its stale 2026-11-24 date.
- 2026-12-10 - Volatile refresh: recorded the train advancing to v0.18.3 (2026-12-10, connectors per agent) after v0.18.2 (2026-12-07), and repaired the Status prose the matrix cell had run ahead of.
- 2026-12-11 - Volatile refresh: recorded the train at v0.18.6 (2026-12-10), with the Status prose brought level with the matrix cell it had run behind.

- 2026-12-12 - Volatile refresh: recorded the train at v0.18.7 (2026-12-11, one file browser and CLI-resizable session computers).
- 2026-12-13 - Volatile refresh: recorded the train at v0.18.8 (2026-12-13, paid-plan upgrade during a free trial).
- 2026-12-13 - Volatile refresh with a pricing finding: the Free plan's no-card 500 monthly credits are replaced by a card-required 7-day trial of the same 500 credits, after which Credits starts at $50 a month; Pricing rewritten and a Price history row appended.
- 2026-12-14 - Recorded the v0.18.13 release (2026-12-14).
- 2026-12-15 - Recorded the v0.18.15 release (2026-12-15).
- 2026-12-16 - Recorded the v0.18.16 release (2026-12-16).
- 2026-12-17 - Recorded the v0.18.17 release (2026-12-17).
- 2026-12-20 - Volatile refresh: recorded the v0.18.21 release (2026-12-20).
- 2026-12-22 - Volatile refresh: recorded the v0.18.24 release (2026-12-22).
- 2026-12-23 - Volatile refresh: recorded the train at v0.18.26 (2026-12-22).
- 2026-12-25 - Volatile refresh: recorded v0.18.28 (2026-12-24) as the train head with the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-26 - Volatile refresh: recorded v0.18.29 (2026-12-26) as the train head (GitHub API).
- 2026-12-31 - Recorded the train head moving to v0.18.33 (2026-12-30) (GitHub releases feed).

## See also

- [Dify](../dify/index.md) - the platform-tier precedent with the friendlier license and a visual builder instead of swarm sessions
- [AutoGPT](../autogpt/index.md) - the other autonomous-agent platform that rebuilt itself around a hosted tier
- [Omnara](../omnara/index.md) - the control plane over your own machine pools, where Kortix supplies the computers
- [Hive](../hive/index.md) - the other runtime whose lead agent spawns workers; Hive clones one Queen on one runtime, Kortix hands work out to separate computers
- [Sandcastle](../sandcastle/index.md) - the TypeScript library that also gives each agent a cloud sandbox, as a library rather than a platform

## References

- https://api.github.com/repos/kortix-ai/CompanyOS - repository metadata: created 2024-10-05, default branch dev, pushed 2026-11-24, 20,789 stars, 3,477 forks, 80 open issues, license detected NOASSERTION, as of 2026-11-24.
- https://raw.githubusercontent.com/kortix-ai/CompanyOS/dev/README.md - the cloud-native agent harness pitch, the session, trigger, swarm, and outcome model, the connector and reach tables, self-hosting with Platinum sandboxes, the security and SOC 2 line, and the white-label condition.
- https://raw.githubusercontent.com/kortix-ai/CompanyOS/dev/LICENSE - the Elastic License 2.0 terms, hosted-service and license-key limits included. <!-- preflight-license: unknown -->
- https://kortix.com/docs/guide - the Outcomes guide: a separate verifier session that did none of the work decides each criterion, only Kortix can change a goal's record, and goals are experimental and off by default under a Workspace feature flag.
- https://api.github.com/repos/kortix-ai/CompanyOS/releases?per_page=8 - the release feed, v0.16.5 (2026-11-25) back to v0.15.11 (2026-11-14); re-fetched 2026-11-25.
- https://api.github.com/repos/kortix-ai/CompanyOS/contributors?per_page=10 - the contributor split (markokraemer 8,756, Ino-Bagaric 3,714, agent-kortix 2,403, as of 2026-12-05).
- https://api.github.com/repos/kortix-ai/CompanyOS/pulls/11093 - the Kortix CompanyOS rebrand pull request, merged 2026-10-29.
- https://api.github.com/repos/kortix-ai/suna - the old repository path, which resolves to kortix-ai/CompanyOS.
- https://kortix.com/changelog/releases/page/5 - the release history page now holding the v0.14.0 notes of 2026-10-16 (one credits plan, Enterprise as a feature layer, trials gone) above the v0.13.51 notes of 2026-10-06, which list the 2026-10-04 AI Operating System rename and its same-day revert.
- https://kortix.com/changelog/releases/page/4 - the release history page now holding v0.14.4 to v0.14.14 (2026-10-30 to 2026-11-01); it carried the v0.14.0 notes when the note was created, and they moved to page 5 as the history grew.
- https://kortix.com/pricing - the Free, Credits, and Enterprise plans, the credit and compute rates, and the model-billing rules, as of 2026-12-09 (re-read unchanged since 2026-12-03).
- https://kortix.com/security - the vendor's security page: one isolated machine per session, merge deny-by-default for agents, SAML 2.0 and SCIM, and SOC 2 Type I with no other certification claimed.
- https://finance.yahoo.com/news/kortix-relaunches-bring-open-source-180000954.html - the 2025-11-18 relaunch press release naming the founders and the April 2025 launch of Suna.
- https://theindependentai.com/tool/kortix - the third-party directory assessment: Elastic License 2.0 reading, the white-label condition, approval rules off until set, and no hands-on test, checked 2026-11-13.
- https://hn.algolia.com/api/v1/search?query=Kortix&hitsPerPage=20 - the six Hacker News stories naming Suna or Kortix on the 2026-12-05 re-read, none above 4 points.
- https://kortix.com - the home page banner for Loopmaxxing, read 2026-12-05
- https://loopmaxxing.sh/ - the Loopmaxxing page that kortix.com/loopmaxxing redirects to: agents set up by one prompt on Claude Code, Codex, Cursor, OpenCode, or pi and started by triggers, read 2026-12-05
- https://api.github.com/repos/kortix-ai/software-factory - the reference-loop template repository: 2 stars, no license, created 2026-11-10, as of 2026-12-05
- https://raw.githubusercontent.com/kortix-ai/software-factory/main/README.md - the template README's closing line, which calls Kortix open source at the retired kortix-ai/suna address
