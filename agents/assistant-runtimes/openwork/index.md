---
title: OpenWork
created: 2026-08-30
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, assistant-runtimes, cowork, desktop, open-source]
readability: 3
audience_notes: >
  Engineers and non-engineers choosing a desktop agent workspace as an open alternative to Claude Cowork.
  Assumes you know what OpenCode and MCP are.
---

OpenWork is a free, MIT-licensed desktop app for macOS, Windows, and Linux that runs AI agent sessions on local files with shared skills, MCP connections, browser automation, and scheduled tasks, positioned as the open alternative to Anthropic's Claude Cowork and built on top of OpenCode.

**OpenWork is the Cowork clone that outlived the clone jokes: seven and a half months of signed, weekly releases to about 24k stars, an MCP gateway that makes its skills portable to any agent, and a license split that is the first thing a serious adopter should read.**

## What it is

An Electron desktop workspace for agent cowork sessions: chat on local files, install and run skills, automate Chrome, schedule tasks, and reuse capabilities across agents through the OpenWork MCP gateway (`search_capabilities` / `execute_capability`), so the same skills work from Claude Code, Codex, Cursor, or any MCP client.
It wraps OpenCode as its runtime, so any model OpenCode supports works, with BYO keys and local models; desktop mode keeps files local, and a web version plus an enterprise control plane (OpenWork Den: skill publishing, policies, SSO) round out the surface.
License is directory-split: the root LICENSE file puts everything outside `ee/` under MIT and `ee/` under the OpenWork Enterprise Edition (EE) License in `ee/LICENSE`, which requires a subscription for production use except for organizations of up to five users (excluding the Enterprise Features), a 30-day internal evaluation, and development or testing, converts each version to MIT on the second anniversary of its first public release, and leaves versions from before the EE License under the Functional Source License 1.1.
By different-ai (Benjamin Shafii), YC-backed.

## Status

Alive and shipping hard: 24,080 stars and 2,434 forks as of 2026-10-14, created 2026-01-14, 448 open issues and PRs (106 of them issues) with `dev` the default branch and `main` still without commits, `dev` last committed on 2027-01-01, as of 2027-01-01.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=different-ai/openwork&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=different-ai/openwork&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=different-ai/openwork&type=date&legend=top-left" />
</picture>

v0.18.42 on 2026-09-02 (signed Windows installers) through v0.18.54 on 2026-09-25, multiple releases per week, then v0.18.55 and v0.18.56 on 2026-10-03 after a week-long pause, v0.18.57 on 2026-10-07, v0.18.58 on 2026-10-13, v0.18.59 on 2026-10-20, v0.18.60 on 2026-10-22, v0.18.61 and v0.18.62 on 2026-10-23 (pop-out computer view and floating browser windows, then OneDrive and SharePoint file support), and v0.18.63 on 2026-10-26 (importing Claude chats and Claude Code sessions into a workspace from Settings, connected files on OpenCode v2 with Google Drive, OneDrive, and SharePoint saving edits back and Gmail draft attachments, and computer use on Windows), and v0.18.64 on 2026-11-03 (public, Cloud, and enterprise Electron builds split onto separate artifact names and updater manifests, with Windows installers now signed using Microsoft Artifact Signing), and v0.18.65 on 2026-11-05 (the same build split continuing: public artifacts on the openwork-* convention, Cloud artifacts requiring sign-in without enterprise activation, and separate updater manifests per build type), and v0.18.66 on 2026-11-10 (the split formalized: enterprise artifacts named openwork-enterprise-* beside the public and Cloud conventions, each build type on its own updater manifest, and Windows installers signed using Microsoft Artifact Signing), and v0.18.67 landing 2026-11-13 (the AI Gateway rollout completing: Auth and Security, config import and export, gateway API keys for other tools, custom OpenAI-compatible providers, and Smart Routers now available to every organization including self-hosted deployments, TrueFoundry joining the provider picker directly, and organizations that had not enabled Auth and Security gaining 30-day session limits plus admin identity re-confirmation after 15 minutes for sensitive actions), and v0.18.68 landing 2026-11-18 carrying the same build-split conventions (public artifacts on the openwork-* naming convention, Cloud artifacts on openwork-cloud-* requiring sign-in without enterprise activation, enterprise artifacts on openwork-enterprise-*, separate updater manifests per build type, and Windows installers signed using Microsoft Artifact Signing) v0.18.69 and v0.18.71 landing 2026-11-19 carrying the same build-split conventions (v0.18.70 has no published release), and v0.18.72 landing 2026-11-23 (teams importing custom skills from Claude or GitHub and moving skills as ZIP files with their supporting files, suggested commands run straight from chat, clearer AI Gateway setup and sign-in, Workbot offering every app the admin set up, and SSO requirements no longer blocking agents, Workbot, and Automations) v0.18.73 landing 2026-11-25 carrying the same build-split conventions (public artifacts on the openwork-* naming convention, Cloud artifacts requiring sign-in without enterprise activation, enterprise artifacts on openwork-enterprise-* while keeping the standard app identity, separate updater manifests per build type, and Windows installers signed using Microsoft Artifact Signing), and v0.18.74, v0.18.75, and v0.18.76 landing 2026-11-30, 2026-12-01, and 2026-12-04 carrying the same build-split conventions with no further notes, and v0.18.78 landing 2026-12-09 with the same conventions and no notes (v0.18.77 has no published release), and v0.18.79 landing 2026-12-10 with the same conventions and no notes, and v0.18.80 landing 2026-12-14 (Visual Office previews rendering Word and PowerPoint workspace files as formatted pages and slides beside chat instead of a text outline, smoother chat with large conversations reopening without freezing, retired remote links no longer polling in the background, agent questions appearing as compact inline choices, and more features self-hosted by default), and v0.18.81 landing 2026-12-15 (Desktop refreshing a reconnecting client's tools after a server restart so changes made while offline arrive without a manual reconnect, spending-limit declines stopping the retry loop with a pointer to where usage is checked, sign-up and invitation fields recognized by screen readers and autofill, admins buying Enterprise at $25 per person per month in Billing where card billing exists, TrueFoundry routes dropping stale rates once their pricing goes unverified or retired, and self-hosted APIs letting the managed AWS load balancer close idle connections first to cut the post-idle 502s), and v0.18.82 landing 2026-12-22 carrying the same build-split conventions (public artifacts on the openwork-* naming convention, Cloud artifacts on openwork-cloud-* requiring sign-in without enterprise activation, enterprise artifacts on openwork-enterprise-* while retaining the standard app identity, separate updater manifests per build type, and Windows installers signed using Microsoft Artifact Signing). v0.18.83 landed 2026-12-23 carrying the same build-split conventions with no further notes. v0.18.84 landed 2026-12-29 carrying the same build-split conventions with no further notes. v0.18.85 landed 2026-12-31 carrying the same build-split conventions with no further notes.
**It outlived its launch-week skepticism, and the commit concentration the first reading showed has eased: the founder's account carries 884 of 7,588 commits across 86 contributors as of 2026-12-05, against the 2,911 of roughly 4,000 recorded earlier, with the most prolific account now someone else's at 1,363.**

## Strengths

- Genuine open core with BYO providers and no hosted lock-in for the desktop app.
- The MCP gateway is the real differentiator: capabilities invest once and work from every agent your team runs.
- Extreme velocity with evals, CI hardening, and signed installers.
- A real enterprise path (Den) without abandoning the MIT core.

## Cautions

- Not uniformly open source: the Den control plane is subscription-gated for production beyond five users, and the repo launched with all rights reserved before MIT landed the same day.
- HN-raised security questions were never fully resolved in public: no VM or sandbox boundary between agent and filesystem, and unversioned file edits, treat it like running Claude Code with broad permissions.
- Single-dominant-maintainer risk.
- v0.x software that launched as very alpha, with the macOS notarization status unverified.

## Pricing

Free: $0, the MIT open-source desktop app with BYO keys, macOS, Windows, and Linux downloads, free forever, as of 2026-10-14.
Team: $10 per seat per month, with the first 5 seats free on OpenWork Cloud (API access, SSO/SAML, the extension marketplace, and distributed LLM keys), as of 2026-10-14.
Enterprise: custom pricing (everything in Team plus SCIM provisioning, BYO inference self-hosted or private models, desktop policies and version controls, managed deployment, custom skill development and MCP consulting, rollout support, and the grandfather clause: existing organizations already using SCIM or desktop policies keep full access), as of 2026-10-14.
The pricing page churned a seventeenth time by 2026-10-23: the two add-ons left the page again and the grandfather clause returned, reversing the sixteenth churn, with the Free tier's cloud offer framed as a free OpenWork Cloud plan for up to 5 users, and the three main prices and the Enterprise custom annual tier with its 60-day opt-out unchanged.
It churned an eighteenth time by 2026-10-30: the two add-ons returned to the page and the grandfather clause left again, reversing the seventeenth churn, with the three main prices and the annual Enterprise tier unchanged.
It churned a nineteenth time by 2026-11-04: the two add-ons left the page again and the grandfather clause returned, reversing the eighteenth churn and restoring the seventeenth-churn state, with the three main prices unchanged.
It churned a twentieth time by 2026-11-07: the two add-ons returned to the page and the grandfather clause left again, reversing the nineteenth churn and restoring the eighteenth-churn state, with the three main prices and the annual Enterprise tier with its 60-day opt-out unchanged.
It churned a twenty-first time by 2026-11-11: the two add-ons left the page again and the grandfather clause returned, reversing the twentieth churn and restoring the nineteenth-churn state, with the three main prices unchanged.
It churned a twenty-second time by 2026-11-18: the two add-ons returned to the page and the grandfather clause left again, reversing the twenty-first churn and restoring the twentieth-churn state, with the three main prices and the annual Enterprise tier with its 60-day opt-out unchanged.
It churned a twenty-third time by 2026-11-20: the two add-ons left the page again and the grandfather clause returned, reversing the twenty-second churn and restoring the twenty-first-churn state, with the three main prices and the annual Enterprise tier with its 60-day opt-out unchanged.
It churned a twenty-fourth time by 2026-11-22: the two add-ons returned to the page and the grandfather clause left again, reversing the twenty-third churn and restoring the twenty-second-churn state, with the three main prices and the annual Enterprise tier with its 60-day opt-out unchanged.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-02 | All tiers | First recorded state: Free up to 5 users, Team $20 per seat, Enterprise $50 | https://openworklabs.com/pricing |
| 2026-09-05 | All tiers | Solo $0, Team Starter $10 per seat, Enterprise custom | https://openworklabs.com/pricing |
| 2026-09-07 | All tiers | Enterprise to $40 per user per month, Team Starter renamed to Team | https://openworklabs.com/pricing |
| 2026-09-09 | All tiers | Team $10 per seat up to 100 users, Enterprise $40 per user per month | https://openworklabs.com/pricing |
| 2026-09-12 | Enterprise | Enterprise back to custom pricing, per-user price and user caps dropped | https://openworklabs.com/pricing |
| 2026-09-16 | All tiers | Free tier named Solo, team tier back to Team Starter at $10 per seat with the first 5 seats free | https://openworklabs.com/pricing |
| 2026-09-20 | All tiers | Free tier back to Free at $0 up to 5 users, Team $10 per seat up to 100 users, Enterprise back to $40 per user per month | https://openworklabs.com/pricing |
| 2026-09-21 | All tiers | Free tier renamed Solo (free forever, no user cap stated), Team Starter $10 per seat with the first 5 seats free, Enterprise back to custom pricing with the grandfather clause restored for existing SSO and desktop-policy organizations | https://openworklabs.com/pricing |
| 2026-09-27 | All tiers | Ninth churn: free tier renamed Free with the first 5 Cloud seats free at any team size, team tier renamed Team at $10 per seat with unlimited users, Enterprise fixed at $20 per user per month billed annually, grandfather clause gone from the page | https://openworklabs.com/pricing |
| 2026-09-29 | Team, add-ons | Tenth churn: SSO/SAML moved from Enterprise into Team, and two add-ons introduced, Cloud Computer at $50 per member per month and managed OpenWork models at $10 per user per month; the three main tier prices unchanged | https://openworklabs.com/pricing |
| 2026-10-02 | Enterprise | Eleventh churn: Enterprise returned to custom pricing on an annual contract with a 60-day opt-out (the fixed $20 per user per month gone after three days); Free, Team, and both add-ons unchanged | https://openworklabs.com/pricing |
| 2026-10-06 | All tiers | Twelfth churn: the grandfather clause returned (existing organizations using SCIM or desktop policies keep full access), and the first-5-seats-free OpenWork Cloud offer moved from the Free tier to the Team tier; Free $0, Team $10 per seat, Enterprise custom unchanged | https://openworklabs.com/pricing |
| 2026-10-11 | All tiers | Thirteenth churn: the two add-ons (Cloud Computer at $50 per member per month, OpenWork models at $10 per user per month) left the pricing page and it now lists three tiers only, with API access joining Team and managed deployment, custom skill development, MCP consulting, and rollout support joining Enterprise; the three main prices and the grandfather clause unchanged | https://openworklabs.com/pricing |
| 2026-10-16 | All tiers, add-ons | Fourteenth churn: the two add-ons returned to the pricing page (Cloud Computer $50 per member per month, OpenWork models $10 per user per month, both marked available on Team and Enterprise) and the grandfather clause left the page again; Free $0, Team $10 per seat, Enterprise custom annual with 60-day opt-out unchanged | https://openworklabs.com/pricing |
| 2026-10-17 | All tiers, add-ons | Fifteenth churn: the two add-ons left the page again and the grandfather clause returned, both reversing the fourteenth churn; Free $0, Team $10 per seat, Enterprise custom annual with 60-day opt-out unchanged | https://openworklabs.com/pricing |
| 2026-10-21 | All tiers, add-ons | Sixteenth churn: the two add-ons returned to the page again (Cloud Computer $50 per member per month, OpenWork models $10 per user per month, both marked available on Team and Enterprise) and the grandfather clause left again, back to the fourteenth churn's state; Free $0, Team $10 per seat, Enterprise custom annual with 60-day opt-out unchanged | https://openworklabs.com/pricing |
| 2026-10-23 | All tiers, add-ons | Seventeenth churn: the two add-ons left the page again and the grandfather clause returned, reversing the sixteenth churn; the Free tier's cloud offer is framed as a free OpenWork Cloud plan for up to 5 users, and Free $0, Team $10 per user per month, Enterprise custom annual with 60-day opt-out unchanged | https://openworklabs.com/pricing |
| 2026-10-30 | All tiers, add-ons | Eighteenth churn: the two add-ons returned to the page again (Cloud Computer $50 per member per month, OpenWork models $10 per user per month, both marked available on Team and Enterprise) and the grandfather clause left again, reversing the seventeenth churn; Free $0, Team $10 per user per month, Enterprise custom annual with 60-day opt-out unchanged | https://openworklabs.com/pricing |
| 2026-11-04 | All tiers, add-ons | Nineteenth churn: the two add-ons left the page again and the grandfather clause returned, reversing the eighteenth churn and restoring the seventeenth-churn state; Free $0, Team $10 per user per month, Enterprise custom unchanged | https://openworklabs.com/pricing |
| 2026-11-07 | All tiers, add-ons | Twentieth churn: the two add-ons returned to the page again (Cloud Computer $50 per member per month, OpenWork models $10 per user per month, both marked available on Team and Enterprise) and the grandfather clause left again, reversing the nineteenth churn; Free $0, Team $10 per user per month, Enterprise custom annual with 60-day opt-out unchanged | https://openworklabs.com/pricing |
| 2026-11-11 | All tiers, add-ons | Twenty-first churn: the two add-ons left the page again and the grandfather clause returned, reversing the twentieth churn and restoring the nineteenth-churn state; Free $0 (framed as a free OpenWork Cloud plan for up to 5 users), Team $10 per user per month, Enterprise custom unchanged | https://openworklabs.com/pricing |
| 2026-11-18 | All tiers, add-ons | Twenty-second churn: the two add-ons returned to the page again (Cloud Computer $50 per member per month, OpenWork models $10 per user per month, both marked available on Team and Enterprise) and the grandfather clause left again, reversing the twenty-first churn; Free $0, Team $10 per user per month, Enterprise custom annual with 60-day opt-out unchanged | https://openworklabs.com/pricing |
| 2026-11-20 | All tiers, add-ons | Twenty-third churn: the two add-ons left the page again and the grandfather clause returned, reversing the twenty-second churn and restoring the twenty-first-churn state; Free $0, Team $10 per user per month, Enterprise custom annual with 60-day opt-out unchanged | https://openworklabs.com/pricing |
| 2026-11-22 | All tiers, add-ons | Twenty-fourth churn: the two add-ons returned to the page again (Cloud Computer $50 per member per month, OpenWork models $10 per user per month, both marked available on Team and Enterprise) and the grandfather clause left again, reversing the twenty-third churn; Free $0, Team $10 per user per month, Enterprise custom annual with 60-day opt-out unchanged | https://openworklabs.com/pricing |

## Compared to

- Claude Cowork: polished, closed, subscription-tied with managed security, and as of 2026-09-16 merging into Claude chat itself, which narrows the workflow gap OpenWork was built for (Anthropic's Cowork product page billed the product as "Claude Cowork is now just Claude" on the 2026-12-05 read and as "Cowork is now part of Claude" on the 2026-12-28 re-read, rolling out to Pro, Max, and Ultra plans); choose OpenWork for parity workflows without vendor or model lock-in.
- [Superset](../../orchestration/superset/index.md): the developer-IDE side of the same open wave; choose Superset for coding workflows, OpenWork for files-and-skills knowledge work beyond code.
- [Eigent](../eigent/index.md): the multi-agent workforce desktop; choose OpenWork for the OpenCode ecosystem and MCP portability, Eigent for visual multi-agent teams.

## Bottom line

**Recommended for mixed technical and non-technical teams that want Cowork-style agent work on their own machines and models, with skills that port across every agent they run.**
Not for teams that need a sandboxed security boundary the product does not provide, or uniform open-source licensing including the enterprise tier.

## Changes

- 2026-08-30 - Created in the Assistant runtimes category, recording the OpenCode-based Cowork alternative with license-split and security-boundary cautions.
- 2026-09-02 - Updated pricing: Free up to 5 users, Team $20 per seat, Enterprise $50.
- 2026-09-05 - Updated pricing again: Solo free, Team Starter $10 per seat, Enterprise custom.
- 2026-09-07 - Recorded Enterprise moving to $40 per user per month and Team Starter renamed to Team.
- 2026-09-09 - Updated pricing again: Team $10 per seat up to 100 users, Enterprise $40 per user per month.
- 2026-09-12 - Dropped the $40 per user and 100-user caps, moving Enterprise back to custom pricing.
- 2026-09-16 - Pricing page churned again: the free tier is named Solo and the paid team tier is back to Team Starter at $10 per seat with the first 5 seats free; releases through v0.18.48 recorded.
- 2026-09-18 - Recorded Claude Cowork merging into Claude chat itself (announced 2026-09-16), updating the comparison baseline; pricing re-checked unchanged.
- 2026-09-20 - Pricing churned a seventh time: the free tier is named Free and capped at 5 users, Team is $10 per seat up to 100 users, and Enterprise returned to $40 per user per month, the grandfather clause is gone from the pricing page, and a Price history table now records the full churn.
- 2026-09-21 - Pricing churned an eighth time: the free tier is renamed Solo (free forever, no user cap stated), the team tier is Team Starter at $10 per seat with the first 5 seats free, and Enterprise returned to custom pricing with the grandfather clause restored.
- 2026-09-22 - Recorded releases through v0.18.50 (2026-09-22), with refreshed adoption numbers and pricing re-checked unchanged for a second consecutive day.
- 2026-09-24 - Recorded releases through v0.18.52 (2026-09-24), with refreshed adoption numbers and pricing re-checked unchanged for a fourth consecutive day despite a pricing-presentation note in the v0.18.50 release notes.
- 2026-09-27 - Pricing churned a ninth time: the free tier is named Free with the first 5 Cloud seats free at any team size, the team tier is Team at $10 per seat with unlimited users, and Enterprise is fixed at $20 per user per month billed annually, with the grandfather clause gone from the page; releases through v0.18.54 (2026-09-25) recorded with refreshed adoption numbers.
- 2026-09-29 - Pricing churned a tenth time: SSO/SAML moved from Enterprise into Team, and the page gained two add-ons, Cloud Computer at $50 per member per month and managed OpenWork models at $10 per user per month, with the three main tier prices unchanged; refreshed adoption numbers.
- 2026-10-02 - Pricing churned an eleventh time: Enterprise returned to custom pricing on an annual contract with a 60-day opt-out, undoing the fixed $20 per user per month set on 2026-09-29; Free, Team, and both add-ons unchanged; refreshed adoption numbers.
- 2026-10-03 - Recorded releases resuming after a week: v0.18.55 and v0.18.56 (both 2026-10-03), ending v0.18.54's run as latest, with refreshed adoption numbers and pricing re-checked unchanged (Free $0, Team $10 per seat, Enterprise custom, both add-ons intact).
- 2026-10-06 - Pricing churned a twelfth time: the grandfather clause returned to the Enterprise tier and the first-5-seats-free OpenWork Cloud offer moved from the Free tier to the Team tier, with the three main prices unchanged; refreshed adoption numbers.
- 2026-10-07 - Added the different-ai/openwork star history chart to the Status section.
- 2026-10-07 - Recorded v0.18.57 (2026-10-07) and Anthropic's rename of Claude Cowork to just Claude in the comparison baseline, with refreshed adoption numbers and pricing re-checked unchanged (the twelfth-churn state holds).
- 2026-10-11 - Pricing churned a thirteenth time: the two add-ons (Cloud Computer, OpenWork models) left the pricing page, which now lists three tiers only, while the three main prices and the grandfather clause held; API access, managed deployment, custom skill development, MCP consulting, and rollout support joined the tier lists, with refreshed adoption numbers.
- 2026-10-13 - Recorded v0.18.58 (2026-10-13), with pricing re-checked unchanged (the thirteenth-churn state holds) and refreshed adoption numbers.
- 2026-10-16 - Pricing churned a fourteenth time: the two add-ons returned to the page (available on Team and Enterprise) and the grandfather clause left again, with the three main prices unchanged (Price history row); refreshed adoption numbers.
- 2026-10-17 - Pricing churned a fifteenth time: the two add-ons left the page again and the grandfather clause returned, both reversing the fourteenth churn, with the three main prices unchanged (Price history row); refreshed adoption numbers.
- 2026-10-21 - Recorded v0.18.59 (2026-10-20) following v0.18.58, with refreshed adoption numbers.
- 2026-10-21 - Pricing churned a sixteenth time: the two add-ons returned to the page again and the grandfather clause left again (back to the fourteenth churn's state, the first-5-Cloud-seats-free offer listed on the Free tier), with the three main prices unchanged (Price history row).
- 2026-10-23 - Recorded v0.18.60 (2026-10-22) following v0.18.59, with refreshed adoption numbers.
- 2026-10-23 - Pricing churned a seventeenth time: the two add-ons left the page again and the grandfather clause returned, reversing the sixteenth churn, with the Free tier's cloud offer framed as a free OpenWork Cloud plan for up to 5 users (Price history row).
- 2026-10-25 - Recorded v0.18.61 and v0.18.62 (both 2026-10-23: pop-out computer view and floating browser windows, then OneDrive and SharePoint file support), with pricing re-checked unchanged (the seventeenth-churn state holds) and refreshed adoption numbers.
- 2026-10-28 - Recorded v0.18.63 (2026-10-26: importing Claude chats and Claude Code sessions, connected files on OpenCode v2 with Google Drive, OneDrive, and SharePoint save-back plus Gmail drafts, and Windows computer use), with pricing re-checked unchanged (the seventeenth-churn state holds) and refreshed adoption numbers.
- 2026-10-30 - Pricing churned an eighteenth time: the two add-ons returned to the page and the grandfather clause left again, reversing the seventeenth churn, with the three main prices and the annual Enterprise tier unchanged (Price history row); refreshed adoption numbers.
- 2026-11-04 - Recorded v0.18.64 (2026-11-03: public, Cloud, and enterprise Electron builds split onto separate artifact names and updater manifests, Windows installers signed using Microsoft Artifact Signing), with refreshed adoption numbers.
- 2026-11-04 - Pricing churned a nineteenth time: the two add-ons left the page again and the grandfather clause returned, reversing the eighteenth churn, with the three main prices unchanged (Price history row); refreshed adoption numbers.
- 2026-11-07 - Recorded v0.18.65 (2026-11-05, the v0.18.64 build split continuing: public artifacts on the openwork-* convention, Cloud artifacts requiring sign-in without enterprise activation, separate updater manifests per build type), with refreshed adoption numbers.
- 2026-11-07 - Pricing churned a twentieth time: the two add-ons returned to the page and the grandfather clause left again, reversing the nineteenth churn, with the three main prices and the annual Enterprise tier unchanged (Price history row); refreshed adoption numbers.
- 2026-11-11 - Recorded v0.18.66 (2026-11-10, the build split formalized: enterprise artifacts named openwork-enterprise-* beside the public and Cloud conventions, separate updater manifests per build type, Windows installers signed using Microsoft Artifact Signing), with refreshed adoption numbers.
- 2026-11-11 - Pricing churned a twenty-first time: the two add-ons left the page again and the grandfather clause returned, restoring the nineteenth-churn state, with the three main prices unchanged (Price history row).
- 2026-11-13 - Recorded v0.18.67 (2026-11-13, the AI Gateway rollout completing for every organization including self-hosted deployments), with pricing re-checked unchanged (the twenty-first-churn state holds) and refreshed adoption numbers.
- 2026-11-18 - Recorded v0.18.68 (2026-11-18, the build-split conventions carried onto the release: public, Cloud, and enterprise artifact names, separate updater manifests, signed Windows installers), with refreshed adoption numbers.
- 2026-11-18 - Pricing churned a twenty-second time: the two add-ons returned to the page and the grandfather clause left again, reversing the twenty-first churn and restoring the twentieth-churn state, with the three main prices and the annual Enterprise tier unchanged (Price history row).
- 2026-11-20 - Recorded v0.18.69 and v0.18.71 (both 2026-11-19, the build-split boilerplate carried; v0.18.70 has no published release), with refreshed adoption numbers.
- 2026-11-20 - Pricing churned a twenty-third time: the two add-ons left the page again and the grandfather clause returned, reversing the twenty-second churn and restoring the twenty-first-churn state, with the three main prices unchanged (Price history row).
- 2026-11-22 - Pricing churned a twenty-fourth time: the two add-ons returned to the page and the grandfather clause left again, reversing the twenty-third churn and restoring the twenty-second-churn state, with the three main prices and the annual Enterprise tier unchanged (Price history row); refreshed adoption numbers.
- 2026-11-24 - Recorded v0.18.72 (2026-11-23, skills imported from Claude or GitHub and moved as ZIP files with their supporting files, suggested commands run from chat, AI Gateway setup and sign-in fixes, Workbot on every admin-connected app, and SSO no longer blocking agents, Workbot, and Automations), with pricing re-checked unchanged (the twenty-fourth-churn state holds) and refreshed adoption numbers.
- 2026-11-26 - Rotation re-verification: every cited URL re-fetched live (repo, README, the releases API and the v0.18.42 tag page, the product site, the pricing page, the launch thread, Anthropic's help center article), recorded v0.18.73 (2026-11-25, the build-split conventions carried: public, Cloud, and enterprise artifact names, separate updater manifests, signed Windows installers), with pricing re-checked unchanged (the twenty-fourth-churn state holds) and refreshed adoption numbers.
- 2026-12-01 - Resolved the preflight license finding: the root LICENSE and the `ee/LICENSE` EE License read, the directory split stated from the texts (subscription for production use, the five-user, 30-day evaluation, and development-or-testing exceptions, MIT on each version's second anniversary, FSL-1.1 history), and the Reference line marked resolved; recorded v0.18.74 and v0.18.75 (2026-11-30 and 2026-12-01, the build-split conventions carried) with the open issue count and the last push date refreshed.
- 2026-12-04 - Recorded v0.18.76 (2026-12-04, the build-split conventions carried: public, Cloud, and enterprise artifacts on separate updater manifests), with refreshed issue counts.
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched live (the repo, README, and both license files, the releases API and the v0.18.42 tag page, the product site, the pricing page, the launch thread, and Anthropic's help center article), v0.18.76 (2026-12-04) confirmed still the latest release, pricing unchanged from the twenty-fourth churn (Team $10 per user per month, the annual Enterprise tier with its 60-day opt-out, and both add-ons on the page), with the open issue count and the last commit date refreshed; re-attributed the "Claude Cowork is now just Claude" wording to Anthropic's Cowork product page, the help center article now describing the new Claude experience combining chat and Cowork.
- 2026-12-05 - Corrected the Status commit-concentration claim: the contributors API read on 2026-12-05 attributes 884 of 7,588 commits across 86 contributors to the founder's account (benjaminshafii), with the most prolific account at 1,363, against the earlier reading of 2,911 of roughly 4,000.
- 2026-12-08 - Corrected the Status branch clause: `dev` is the repository's default branch and `main` answered 404 on 2026-12-08, where the note last read `main` committed on 2026-12-04 (v0.18.76 still the latest release); refreshed the open issue count and the last push date.
- 2026-12-09 - Recorded v0.18.78 (2026-12-09, the same build-split conventions and no notes, v0.18.77 unpublished), with the `dev` default branch and the `main` 404 re-checked and refreshed issue counts.
- 2026-12-10 - Recorded v0.18.79 (2026-12-10, the same build-split conventions and no notes), re-checked the `dev` default branch and the `main` 404, and refreshed the open issue count and the last push date.

- 2026-12-11 - Refreshed the open issue count and the last push date, with the `dev` default branch and the `main` 404 re-checked (v0.18.79 still the latest release).
- 2026-12-12 - Refreshed the open issue count and the last push date, with the `dev` default branch and the `main` 404 re-checked (v0.18.79 still the latest release).
- 2026-12-13 - Refreshed the open issue count and the last push date, with the `dev` default branch and the `main` 404 re-checked (v0.18.79 still the latest release).
- 2026-12-15 - Recorded v0.18.80 (2026-12-14: visual Office previews beside chat, chat smoothing, and more features self-hosted by default), with the open issue count and the last push date refreshed and the `main` 404 re-checked.
- 2026-12-16 - Recorded v0.18.81 (2026-12-15: tools refreshing after a disconnect, spending-limit declines stopping retries, accessible sign-up and invitation fields, Enterprise at $25 per person per month in Billing, TrueFoundry stale-rate drops, and the post-idle 502 fix for self-hosters), with the open issue count and the last push date refreshed and the `dev` default branch and the `main` 404 re-checked.
- 2026-12-17 - Refreshed the open issue count and the last push date (v0.18.81 still the latest release), with the `dev` default branch and the `main` 404 re-checked.
- 2026-12-18 - Refreshed the open issue count and the last push date, with the `dev` default branch and the `main` 404 re-checked (v0.18.81 still the latest release).
- 2026-12-20 - Refreshed the open issue count and the last push date, with the `dev` default branch and the `main` 404 re-checked (v0.18.81 still the latest release).
- 2026-12-22 - Recorded v0.18.82 (2026-12-22, the build-split conventions train), with the open issue count and the last push date refreshed and the `main` 404 re-checked.
- 2026-12-23 - Recorded v0.18.83 (2026-12-23: artifact naming split into public openwork-*, cloud openwork-cloud-* requiring sign-in without enterprise activation, and enterprise openwork-enterprise-*, with separate updater manifests per channel), with the open issue count and the last commit date refreshed and the `main` 404 re-checked.
- 2026-12-28 - Refreshed the open issue count and the last push date, with the `dev` default branch committed 2026-12-28 and the `main` re-check still finding no commits (v0.18.83 still the latest release); the Compared-to line and both Cowork reference lines re-dated after the product page's banner changed to "Cowork is now part of Claude".
- 2026-12-29 - Recorded v0.18.84 (2026-12-29, carrying the same build-split conventions with no further notes), with the open issue count refreshed, the `dev` default branch committed 2026-12-29, and the `main` re-check still finding no commits.
- 2026-12-30 - Refreshed the open issue count and the last commit date (the `main` re-check still finding no commits, the `dev` default branch committed 2026-12-30, v0.18.84 still the latest release).

- 2027-01-01 - Recorded v0.18.85 landing 2026-12-31 carrying the same build-split conventions, with the open issue count and the last-committed date refreshed.

## See also

- [Assistant Runtimes Feature Matrix](../assistant-runtimes-feature-matrix/index.md) - the category comparison this note joins
- [OpenCode](../../harnesses/opencode/index.md) - the runtime it wraps
- [Eigent](../eigent/index.md) - the multi-agent counterpart
- [Paperclip](../../control-planes/paperclip/index.md) - the control-plane layer above teams of these

## References

- https://github.com/different-ai/openwork - repository, description, license, adoption numbers
- https://raw.githubusercontent.com/different-ai/openwork/HEAD/LICENSE - the root license text, read 2026-12-01: MIT outside `ee/`, the EE License for `ee/`, and the FSL-1.1 history for earlier versions, reported by GitHub as NOASSERTION <!-- preflight-license: unknown -->
- https://raw.githubusercontent.com/different-ai/openwork/HEAD/ee/LICENSE - the EE License terms, read 2026-12-01: subscription for production use, the five-user, 30-day evaluation, and development-or-testing exceptions, and MIT on each version's second anniversary
- https://raw.githubusercontent.com/different-ai/openwork/HEAD/README.md - the directory-split licensing terms and gateway
- https://openworklabs.com - product scope and the built-on-OpenCode positioning
- https://openworklabs.com/pricing - the tiers for the pricing rows
- https://api.github.com/repos/different-ai/openwork/releases - the release tags through v0.18.76 (2026-12-04; v0.18.70 has no published release)
- https://github.com/different-ai/openwork/releases/tag/v0.18.42 - release cadence and installer signing
- https://news.ycombinator.com/item?id=46612494 - the launch thread with the security-boundary questions
- https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork - Anthropic's help center article, which on 2026-12-05 describes the new Claude experience combining chat and Cowork, the "now just Claude" banner wording having moved to the product page, the article re-read live 2026-12-28
- https://claude.com/product/cowork - the Cowork product page carrying the "Claude Cowork is now just Claude" banner when read 2026-12-05 and the "Cowork is now part of Claude" banner when re-read 2026-12-28
