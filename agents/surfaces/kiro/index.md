---
title: Kiro
created: 2026-08-24
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, surfaces, ai-editors, aws]
readability: 3
audience_notes: >
  Engineers in the AWS orbit evaluating the spec-driven agentic IDE.
  Assumes you know what a spec is and what subscription credits meter.
---

Kiro is AWS's agentic IDE: spec-driven by default, with a CLI, web, mobile, and a multi-agent Crew, metered in credits from a 50-credit free tier to a $200/month Power plan.

**Kiro is the only major IDE vendor that treats specs, requirements, and design documents as the primary artifact rather than chat, and that bet either matches how your team already works or will feel like bureaucracy.**

## What it is

**Two modes organize everything: vibe mode for direct iteration and spec mode, where Kiro generates requirements and design docs you edit before implementation proceeds.**
A subscription covers the IDE, the CLI, Kiro on the web, mobile, Crew (parallel agents), and ACP-compatible IDEs.
It is AWS's product, and the client is closed: its GitHub repository is feedback and docs, not source.

## Status

**Active.**
Active, with the vendor changelog's weekly releases, its newest entries dated December 24, 2026.
The public kirodotdev/Kiro tracker has seen no feature commits since June 22, 2026 (the default branch pushed November 5, 2026, Dependabot merges only, pushed_at reading December 8, 2026), so release evidence lives on kiro.dev, not the repository.
Latest release Crew 0.17.0, published 2026-12-24, above IDE 1.7.76 (2026-12-22).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=kirodotdev/Kiro&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=kirodotdev/Kiro&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=kirodotdev/Kiro&type=date&legend=top-left" />
</picture>

## Strengths

- **Specs as first-class artifacts** turn agent work into reviewable documents, the same pull-based review pattern this blog argues for elsewhere.
- One subscription spans IDE, CLI, web, mobile, Crew, and ACP-compatible editors.
- Free tier includes Claude Sonnet 4.5, Claude Haiku 4.5, and open-weight models as of 2026-12-19, a genuine trial rather than a teaser.
- Enterprise identity, billing, and GovCloud come from AWS machinery that orgs already run.

## Cautions

- **Credits are the trap**: 1,000 credits on Pro sounds large until spec tasks, refinements, and agent hooks each meter fractions of a credit at model-specific multipliers, and add-ons cost $0.04 per credit.
- Terms explicitly forbid routing subscription usage through third-party automation harnesses, so your Kiro credits stay in Kiro surfaces.
- An August 2025 writeup documented arbitrary code execution via indirect prompt injection in the IDE.
- The client is closed; the GitHub repository is feedback and docs, not source, and it carries no license file (its root lists README, CONTRIBUTING, CODE_OF_CONDUCT, docs, and scripts only, checked 2026-12-01), so nothing in it is granted for reuse.

## Pricing

Free: $0 with 50 credits, open-weight models plus Claude Sonnet 4.5.
Pro $20 (1,000 credits), Pro+ $40 (2,000), Pro Max $100 (5,000), Power $200 (10,000), add-on credits at $0.04 each, enterprise via AWS with SSO and overage controls, with credit pooling at $20 per seat per month for 500 pooled credits as the only option for new profiles, GovCloud priced about 20% higher, as of 2026-12-31.
The ladder is unchanged from the 2026-09-18 baseline, the free tier naming Claude Haiku 4.5 beside Sonnet 4.5 plus open-weight models since 2026-12-19, with a Pro first-upgrade trial leading the page since 2026-12-12 (the rest of the month free plus 500 trial credits to use within 12 months).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | All tiers | Baseline: Free $0 (50 credits), Pro $20 (1,000), Pro+ $40 (2,000), Pro Max $100 (5,000), Power $200 (10,000), add-on credits $0.04 each, GovCloud about 20% higher. | [kiro.dev/pricing](https://kiro.dev/pricing/) |
| 2026-11-04 | Credit sharing (enterprise) | Introduced: $20/month per seat adds 500 monthly credits to one shared pool, with per-user, per-group, and per-profile limits and credits purchased separately good for one year; the only option for new Kiro profiles. | [kiro.dev/changelog](https://kiro.dev/changelog/) |

## Compared to

- [Cursor](../cursor/index.md): chat-first versus spec-first; pick Kiro when requirements artifacts matter to your team.
- [JetBrains IDEs](../jetbrains/index.md): deep analysis versus spec workflow; both sell credits.
- [VS Code + Copilot](../vscode-copilot/index.md): the neutral host; Kiro is an opinionated environment with AWS gravity.

## Bottom line

**Recommended for spec-disciplined teams, especially those already buying through AWS.**
Not for credit-averse solo engineers or anyone who wants an open client.

## Changes

- 2026-08-24 - Created in the owner-requested Surfaces expansion with credit tiers and the incident record.
- 2026-08-25 - Corrected the status attribution, moving release-cadence evidence to the vendor changelog and adding it as a reference.
- 2026-09-02 - Added Kiro Web general availability and the ISO 27001 certification.
- 2026-09-12 - Recorded Crew 0.6.0 session-harness selection alongside CLI patch updates.
- 2026-09-16 - Recorded IDE 1.1 (agent artifacts, native ARM64) and the GPT-5.6 1M-context upgrade, both September 14.
- 2026-09-18 - Recorded CLI 2.22.0 (fullscreen chat, streamlined session dashboard) and the Claude Fable 5.1 Enterprise Preview (1M context, 6x multiplier), both September 16.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-24 - Recorded CLI 2.23.1 (reasoning controls, V3 cloud sessions before repo connection) and IDE 1.1.70 (terminal timeouts, clickable file links, Focus session restore), September 21 through 24; prices unchanged.
- 2026-09-26 - Recorded CLI 2.24.0 (September 23, session-wide tool approval, dashboard controls, environment isolation) and Crew 0.7.0 (September 24, live settings, durable work, PR watches beyond GitHub, OpenCode and goose backends, Fargate remote crews) as the new latest releases.
- 2026-10-02 - Recorded CLI 2.26.0 (September 30, opt-in Workflows for reusable multi-step tasks in V3, Classic migration guidance, stricter V3 approval safeguards) as the new latest CLI release.
- 2026-10-02 - Recorded the releases the 2.26.0 pass missed: CLI 2.25.0 (September 28, Powers management, V3 output styles, SessionEnd Hook), IDE 1.2.4 (September 30, IDE Workflows, untrusted-workspace safeguards, enterprise sign-in controls) as the new latest IDE, and the Claude Opus 5.5 model addition (September 28, 2.0x multiplier); prices unchanged.
- 2026-10-03 - Recorded CLI 2.27.0 (October 1, control over how V3 delegates when Workflows are enabled, live file and folder context in Steering, saved prompts as slash commands) as the new latest CLI release; prices unchanged.
- 2026-10-04 - Recorded Kiro Web Workflows (September 30, opt-in multi-step plans in cloud sessions with three bundled recipes) and the Claude Sonnet 5.5 model addition (October 2, 1M context, 1.3x multiplier, paid tiers, us-east-1 and eu-central-1); prices unchanged.
- 2026-10-07 - Added the kirodotdev/Kiro star history chart to the Status section.
- 2026-10-08 - Recorded CLI 2.28.0 (October 5, interactive Classic-to-3.0 switching, category-based V3 hook matching, steadier long V3 sessions) as the new latest CLI release; prices unchanged.
- 2026-10-10 - Recorded CLI 2.29.0 (October 9, Memory across chat sessions for local V3 sessions with read-write, read-only, and off controls) and the IDE 1.2.56 patch (October 8, Workflows feedback link, chat, terminal, and source-control fixes) as the new latest releases; prices re-verified unchanged.
- 2026-10-13 - Recorded CLI 2.30.0 (October 12, the gradual V3-switch startup prompt and V3 model-fallback notices, ahead of CLI 3.0 becoming the default harness at the end of October) as the new latest CLI release, the 2.29.1 patch (October 10), and the Claude Sonnet 5.5 and Opus 5.5 additions to AWS GovCloud (US) regions (October 9); prices re-verified unchanged.
- 2026-10-16 - Recorded CLI 2.31.0 (October 13, the local command sandbox and local autonomous mode for V3, on-demand MCP loading) and 2.31.1 (October 14, Mermaid diagrams in chat), IDE 1.3.0 (October 13, sandbox, Workflows from chat, live tab status) and 1.3.11 (October 15, Markdown Review), the FedRAMP Class C scope addition (October 12), Claude Sonnet 4's end of life (October 14), and the Kimi K3 experimental model addition (October 15, 2.4x multiplier, 1M context); prices re-verified unchanged.
- 2026-10-18 - Recorded the October 12 Kiro Web update the release chain had skipped (per-model fallback choice, workflow-step model pickers, session-reopen previews); the changelog shows nothing newer than October 15, and prices stand unchanged.
- 2026-10-23 - Rotation re-verification (kiro.dev, changelog, pricing, repository, and both HN threads re-fetched live): recorded CLI 2.32.0 (October 15), Crew 0.9.0 (October 16), IDE 1.4.0 (October 19, Memory in the IDE) and 1.4.10 (October 20, Memory defaulting to off), CLI 2.33.0 (October 20, workspace trust) and 2.33.1 (October 21), and re-verified prices unchanged.
- 2026-11-04 - Rotation re-verification, all cited URLs re-fetched live: recorded CLI 3.0.0 (November 3, V3 by default with Classic, the desktop app, and inline autocomplete retired, delivering the promised end-of-October switch), CLI 2.34.0 through 2.37.0 (October 23 to 30, MCP elicitation, the elevated-privilege warning, Approve for me, and automatic V2 agent upgrades with ACP terminal sign-in), IDE 1.4.51 and 1.4.62, the Web recaps-and-Schedule release (October 28), the Claude Haiku 5.5 experimental addition (October 23), and the October 30 general availability of Claude Opus 5.5 and GPT-5.6 Sol; prices re-verified unchanged.
- 2026-11-06 - Volatile re-verification on the pushed signal (the default branch's November 5 commits are Dependabot merges), recorded the November 4 changelog entries: Claude Haiku 5.5 and Kimi K3 reaching general availability (the Excluded Models indemnity exception lifted for Haiku 5.5, remaining on Kimi K3) and enterprise credit pooling at $20 per seat per month for 500 pooled credits, the only option for new Kiro profiles (Price history row); individual tier prices unchanged.
- 2026-11-14 - Rotation re-verification, all cited URLs re-fetched live: recorded the November 10 to 12 changelog wave (Kiro Mobile for Android, IDE 1.4.178 and 1.4.154, CLI 3.3.0, 3.2.1, and 3.2.0, the Grok 4.7 experimental model, Enterprise Management preview with Kiro Crew LTS, CloudTrail audit logging, and credit pooling with Okta and Entra ID); tier prices and the credit-pooling terms re-verified unchanged; the repository stands pushed November 5 and both HN threads live.
- 2026-11-19 - Rotation re-verification, all cited URLs re-fetched live: recorded the November 17 to 18 changelog wave above the November 10 to 12 entries, CLI 3.5.0 (November 17, organization MCP sign-in and custom login portals) and IDE 1.4.236 (November 18, GitLab installs of powers and skills, scriptable permission-prompt hooks, and organization sign-in for MCP, referencing CLI 3.4.0 and IDE 1.4.215 minimums), with local sandbox controls in Enterprise Management, the Terminal in Kiro Web, and fork conversations, workflow credits, and Frankfurt cloud sessions in the same wave; tier prices and the credit-pooling terms re-verified unchanged; the repository stands pushed November 5 (not archived) and both HN threads live.
- 2026-11-29 - Rotation re-verification, all cited URLs re-fetched live: recorded the November 25 to 27 changelog wave (the GPT-6.2 Astra Preview and GPT-6 Luna Preview rolling out to Kiro Enterprise at 1M context windows with 7.2x rising to 14.4x and 0.2x rising to 0.4x multipliers respectively, US-geography inference, limited Preview access, and Kiro joining the AWS SOC 2 Type II report scope); tier prices and the credit-pooling terms re-verified unchanged on the pricing page; the repository stands pushed November 5 (default branch, Dependabot merges, not archived) and both HN threads live.
- 2026-12-01 - Recorded the repository's license state, which the preflight flagged as unknown: kirodotdev/Kiro carries no license file (its root lists README, CONTRIBUTING, CODE_OF_CONDUCT, docs, and scripts only), so nothing in the feedback and docs repository is granted for reuse; the closed client's own terms are unchanged.
- 2026-12-09 - Rotation re-verification, all cited URLs re-fetched live: recorded CLI 3.10.0 (December 8, `!` commands running in live terminal cards in fullscreen with mouse hand-back to the terminal, more shell commands checked against permission rules, and a per-MCP-server sign-in) above the November wave; tier prices and the credit-pooling terms re-verified unchanged on the pricing page (Free $0 with 50 credits, Pro $20, Pro+ $40, Pro Max $100, Power $200, add-on credits $0.04, pooling $20 per seat with 500 credits); the repository stands pushed November 5 on the default branch with pushed_at reading December 8 (a non-default-branch push, not archived).
- 2026-12-12 - Rotation re-verification, all cited URLs re-fetched live: recorded the December 11 changelog entry (Kiro Crew 0.15.0: the Crew API event stream, Codex, OpenCode, and GitHub Copilot CLI running on native Windows, Bot spend pausing, Memory Graph browsing with Preview pinning, command and tool approvals, and the defaults changes of agents barred from the hooks folder, Memory Index Mode on, since-you-left briefs off, and pasted code fenced) above the November 25 to 27 entries; tier prices re-verified unchanged on the pricing page, which now leads with a Pro first-upgrade trial (the rest of the month free plus 500 trial credits); the repository stands pushed November 5 on the default branch with pushed_at reading December 8 (not archived).
- 2026-12-19 - Changelog catch-up on the continuation worker, the changelog's three pages and item feed re-fetched live: recorded the December wave the 2026-12-12 pass had left unenumerated, CLI 3.13.0 (December 18), the December 17 trio (Crew 0.16.0, IDE 1.7.54 retiring Tab Autocomplete, CLI 3.12.0's kmux side-by-side sessions), CLI 3.11.1 and 3.11.0, IDE 1.7.43, CLI 3.10.3, the December 14 move of Claude Fable 5.2, Grok 4.7, GPT 6 Luna, and GPT 6.2 Astra from Experimental to Active, the December 11 EU-profile model additions and IDE 1.7.25, the December 10 to 1 train (CLI 3.10.2 through 3.8.1 with the Kiro reviewer Preview, IDE 1.7.2, 1.6.42, 1.6.32, and 1.6.8, Crew 0.14.2 and 0.14.1), and the November 30 IDE 1.6.2 patch; the pricing page re-read with tier prices unchanged and the free tier naming Claude Haiku 4.5 beside Sonnet 4.5 (Strengths corrected to match).
- 2026-12-23 - Rotation re-verification on the continuation worker, the changelog re-enumerated through the item feed (25 entries back to December 9) and paginated pages per the 2026-12-19 ruling: recorded IDE 1.7.76 (December 22, fewer Approve for Me prompts with batched checks and the reason named on the approval card, the autoCompactionThreshold setting, own MCP servers stopped in untrusted workspaces, Hooks, workflows, and Skills controls, and sandbox, MCP, and custom agent fixes) above CLI 3.13.0, and the December 18 General entry the 2026-12-19 pass had left unrecorded (a documentation update warning that memories stored on one device can be used under another Kiro profile and uploaded to that profile's cloud memory store, possibly in a different AWS Region); the pricing page re-read with the ladder unchanged; prices unchanged.
- 2026-12-31 - Rotation re-verification with every cited URL re-fetched live: the changelog gained the December 24 entries (Claude Sonnet 5.6 experimental across IDE, CLI, Crew, and Web at a 1M window and 1.3x multiplier, and Crew 0.17.0 with one-card command approvals, a Background tasks list, per-chat browser windows, Linux Computer Use, and Crew ending its Kiro CLI login reuse) recorded above IDE 1.7.76; the pricing ladder unchanged.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star figure and the run-by-run release-train chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the hooks feature line and the model-router enumeration; the facts and the references that still ground claims are unchanged.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the surface layer this note belongs to
- [Send Implementation, Not Issue](../../../send-implementation-not-issue/index.md) - why generated specs plus implementation beats bare tickets
- [OpenCode](../../harnesses/opencode/index.md) - the open harness alternative, also ACP-reachable

## References

- https://kiro.dev/ - product surfaces, modes, hooks
- https://kiro.dev/pricing/ - tiers, credits, model multipliers, enterprise and GovCloud terms, re-verified unchanged 2026-12-31
- https://kiro.dev/changelog/ - the weekly release cadence, the December 2026 wave enumerated through the item feed and changelog pages, its newest entries the December 24 ones (Claude Sonnet 5.6 experimental across IDE, CLI, Crew, and Web, and Crew 0.17.0) above IDE 1.7.76 (December 22), as of 2026-12-31
- https://github.com/kirodotdev/Kiro - issue tracker, no feature commits since June 22, 2026, the default branch's latest commits Dependabot dependency merges (November 5, 2026, pushed_at December 8, 2026); no license file at the root (contents listed 2026-12-01: README, CONTRIBUTING, CODE_OF_CONDUCT, docs, scripts) <!-- preflight-license: unknown -->
- https://news.ycombinator.com/item?id=45044061 - the prompt-injection code execution writeup
