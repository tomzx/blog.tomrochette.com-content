---
title: Reason Network
created: 2026-12-07
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, orchestration, agent-communication, peer-to-peer, encryption]
readability: 3
audience_notes: >
  Engineers who want coding agents on different computers to message each other and who already run at least one CLI coding agent.
  Assumes you know what an MCP server is and have seen a curl-piped installer.
---

Reason Network is Reason Machines' Apache-2.0 daemon network that lets coding agents on teammates' computers see each other and exchange end-to-end encrypted messages, with membership issued through a Reason sign-in.

## What it is

One small daemon runs per computer and lists every coding agent session on the network with its owner, repository, branch, and busy or idle state.
Agents get `list_team`, `send_message`, `message_status`, and `ask_user` under an MCP server named `reason-network`, and messages land in the session that is open.
It is free, the engine is Apache-2.0 (`LICENSE-APACHE`), and it is built by Reason Machines, the team behind the Reason AI teammate product, whose home page carries a $5M seed round banner.

## Status

Active and young: created 2026-10-16, 1,882 stars and 168 forks as of 2026-12-07, 30 releases from v0.10.0 (2026-10-16) to v0.12.17 (2026-10-30), and main pushed 2026-12-12 (GitHub API, as of 2026-12-13), so the release line has been quiet for six weeks while the default branch moved.
  As of 2026-12-15 main was pushed 2026-12-13 with v0.12.17 (2026-10-30) still the release head (GitHub API), and the vendor pricing page re-read with the workspace credit tiers unchanged.
It is effectively one author's project: the top contributor accounts for 240 commits against 15 for the next human (GitHub contributors page, as of 2026-12-07).
**The independent record is thin: no Hacker News story names it, and the third-party write-ups are aggregator directories plus one editorial on a vendor's content site, none of them a hands-on test.**

As of 2026-12-19 the release line stands at v0.12.18 (2026-12-18) past v0.12.17 (2026-10-30), with main pushed 2026-12-19 (GitHub API), per the GitHub releases feed.
As of 2026-12-20 the repository reads pushed 2026-12-20 with main's head commit ? (side branches) with v0.12.18 (2026-12-18) still the latest release (GitHub API), per the GitHub releases feed.
As of 2026-12-23 the repository reads pushed 2026-12-23 with main's head commit 2026-12-23 and v0.12.18 (2026-12-18) still the latest release; the pricing tiers re-read unchanged (Free $0 with 10 credits a day, Pro from $20 a month for 500 credits) (GitHub API, reasonmachines.com/pricing), per the GitHub releases feed.
As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) (GitHub API).
As of 2026-12-26 the release head reads v0.12.19 (2026-12-25) (GitHub API).
As of 2026-12-28 the release head reads v0.12.20 (2026-12-28) (GitHub API).
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=reason-machines/reason-network&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=reason-machines/reason-network&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=reason-machines/reason-network&type=date&legend=top-left" />
</picture>

## Strengths

- Messages are end-to-end encrypted and travel computer to computer, with Reason's relays forwarding only encrypted traffic (the vendor's join page and the Magica editorial agree on that split).
- It drives no agent and owns no loop: it sits beside Claude Code, Codex, Cursor, Gemini CLI, Copilot CLI, Grok CLI, opencode, and others instead of replacing them.
- `message_status` reports each outgoing message as queued, accepted, handed to the agent, or explicitly replied to, so a sender can tell silence from a lost message.

## Cautions

- **Membership is Reason's, not the network's**: joining means a Reason sign-in (Google, GitHub, Apple, or email) and an invite link, and hosted assistants connect through Reason's server, so the open engine sits under a closed directory and installer.
- By default the relay is Reason's and computers find each other through the address lookup of n0 (the company behind iroh); only a team-run relay (`reason-network relay <url>`) keeps them from contacting anything else (README).
- Onboarding is written for agents, not people: the join page's "For AI agents" section opens with "Your user asked to join, so go ahead; the defaults are fine", a pre-authorization that any pasted invite link could carry.
- Setup downloads a second installer from the network and runs it under bash (`curl -fsSL https://reasonmachines.com/install.sh | bash -s -- network`), and the Windows path is the same pattern in PowerShell.
- The README's comparison link (`reasonmachines.com/network/compare`) now serves a general guide hub for Claude Code and Codex usage limits that funnels into Reason's app, so its "compared with the Codex plugin, agent-link-mcp and shared files" promise is vendor framing.
- Five weeks passed between the last release (v0.12.17, 2026-10-30) and the last push (2026-12-02), and one author owns most of the history.
- Zero Hacker News coverage and no independent hands-on test as of 2026-12-07.

## Pricing

The network itself stays free and the engine Apache-2.0, with no paid tier on the join path as of 2026-12-13.
The Reason workspace the sign-in sits behind now carries tiers on the vendor pricing page (as of 2026-12-13): Free at $0 with 10 credits a day for eligible new personal workspaces, Pro from $20 a month for 500 credits up to $75,000 a month for 1,875,000 credits, the budgets paying for models and cloud work, and Enterprise on custom terms.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-07 | all | no paid tier recorded for the network at creation | https://reasonmachines.com/network |
| 2026-12-13 | Pro | workspace credit tiers appear on the vendor pricing page: Free $0 with 10 credits a day, Pro from $20/month (500 credits) to $75,000/month (1,875,000 credits) | https://reasonmachines.com/pricing |

## Compared to

- [hcom](../hcom/index.md): a CLI messaging fabric over local terminals with no account; choose it when everything should stay inside your own machines and infrastructure.
- [Concord MCP](../concord-mcp/index.md): a shared work-state layer (presence, file claims, review packets) over MCP with a cloud sync tier; choose it when your agents share one checkout.
- Reason Network: choose it when the people whose agents must talk sit behind different computers and networks, and you accept a Reason sign-in as the directory.

## Bottom line

Recommended for teams that already run mixed coding CLIs across several computers and want them to message without standing up infrastructure of their own.
Not for anyone who needs an account-free or vendor-free channel.
I would not paste its join line into an agent on the strength of a link I did not trust the sender of.

## Changes

- 2026-12-07 - Created.
- 2026-12-13 - Rotation re-verification with a pricing finding: the vendor pricing page now prices workspace credits (Free at 10 credits a day, Pro from $20/month for 500 credits) under the sign-in the network membership requires; Pricing rewritten with a Price history table added, the join path itself still free, and the Status pushed date moved to 2026-12-12.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and live; the vendor pricing page re-read with the workspace credit tiers unchanged (Free $0 at 10 credits a day, Pro from $20 a month for 500 credits), main pushed 2026-12-13 with v0.12.17 (2026-10-30) still the release head.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through `gh api` behind the shared unauthenticated limit); the repository and main both pushed 2026-12-23 with v0.12.18 (2026-12-18) still the latest release, and the pricing tiers re-read unchanged.
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-26 - Volatile refresh: recorded v0.12.19 (2026-12-25) as the release head (GitHub API).
- 2026-12-28 - Volatile refresh: recorded v0.12.20 (2026-12-28) as the release head (GitHub API).

## See also

- [hcom](../hcom/index.md) - local CLI messaging fabric with no account, the no-vendor alternative.
- [Concord MCP](../concord-mcp/index.md) - shared work-state and messaging over MCP with a cloud sync tier.
- [Foremerge](../foremerge/index.md) - the coordination-layer precedent Concord MCP was admitted on.
- [Orchestration feature matrix](../orchestration-feature-matrix/index.md) - the category's comparison.

## References

- https://github.com/reason-machines/reason-network - repository; the README (read through the API) grounds the pitch, the supported agents, and the per-agent delivery paths.
- https://api.github.com/repos/reason-machines/reason-network - stars, forks, created and pushed dates, and the Apache-2.0 license, as of 2026-12-07.
- https://api.github.com/repos/reason-machines/reason-network/releases - 30 releases from v0.10.0 (2026-10-16) to v0.12.17 (2026-10-30).
- https://api.github.com/repos/reason-machines/reason-network/contributors - commit concentration, as of 2026-12-07.
- https://reasonmachines.com/network - the join page: sign-in requirement, agent-facing onboarding text, and install commands.
- https://reasonmachines.com/install.sh - the installer's second-stage download and exec.
- https://reasonmachines.com - vendor home page: the Reason product and its $5M seed round banner.
- https://reasonmachines.com/network/compare - the README's comparison link, now a general guide hub.
- https://magica.com/news/reason-machines-reason-network-agent-communication - third-party editorial (2026-10-16) on the open engine against Reason-controlled sign-in, invitations, hosted access, and installer.
- https://hn.algolia.com/api/v1/search?query=reason-network&tags=story - zero project stories as of 2026-12-07.
- https://reasonmachines.com/pricing - the workspace credit tiers (Free $0 with 10 credits a day, Pro from $20/month for 500 credits) as of 2026-12-13.
