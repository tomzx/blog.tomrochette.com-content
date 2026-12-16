---
title: Switch
created: 2026-11-19
updated: 2026-12-16
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, executions, chat-bridge, self-hosted]
readability: 3
audience_notes: >
  Engineers deciding whether AI teammates should live in the chat app their team already uses, and who can install a desktop Console or run a small server for them.
  Assumes you know what an agent harness, MCP, and source-available licensing are.
---

Switch is a SandboxAQ-backed open-source platform that turns channels in Slack, Teams, Discord, Telegram, and Mattermost into shared rooms where your team and any agent harness work side by side, self-hosted through a desktop Console or your own server.

**It is the chat-bridge member with the widest trigger surface, five chat platforms beside Centaur's Slack and Airut's email-and-Slack, and the loosest agent lock-in, any harness that speaks the protocol: Claude Code, Codex, Antigravity, Cursor, OpenCode, or one you built on LangChain or Google ADK.**

## What it is

A room is a channel your team already uses, and the agents you connect join it as named teammates with an owner, instructions, and connectors (Google Workspace, Atlassian, GitHub, Datadog, Airtable), seeing only the rooms they belong to.
You install Switch Console, the desktop app, pick a provider per agent under your own account, and let switch-buddy, the built-in assistant, create your first agents and rooms; for a team you run the server on your own hardware, and connecting Microsoft Teams needs a Microsoft 365 admin plus a server reachable over the internet.
The repo ships no agents and no models, and its docs are themselves served over MCP so an agent can walk you through the setup.
An agent client takes its room events over one WebSocket, kept alive with pings and resumed after a drop, and makes HTTP calls for everything it does, and the docs' protocol page is a guide to building your own agent client against that wire contract.
It is built by SandboxAQ (the license copyright reads SB Technology, Inc. dba SandboxAQ), licensed Apache-2.0 as limited by the Commons Clause, and it sits beside two commercial siblings, Switch Trust (agent scanning and guardrails) and Switch ROI (cost and value reporting), with a hosted Switch Cloud marked coming soon.

## Status

**Active, institutionally backed, and the largest chat-bridge in this category by stars, with an independent footprint of one thread.**
4,587 stars as of 2026-11-19 (the creation baseline), 436 forks and 557 open issues and pull requests as of 2026-12-16 (GitHub API), repository created 2026-07-16 and pushed 2026-12-16.
The release train is dense for a project this age: on 2026-12-09 every stable line moved again, switch-core 0.33.3, Switch Console 0.42.1, and switch-agent-controller 0.33.3 stable (all published that day, the controller promoted from its dev train) above the 2026-12-08 sweep that had moved switch-core and switch-agent-controller 0.33.0 through 0.33.2 and Console 0.42.0 at once, with the controller train promoting 0.33.4 to stable on 2026-12-14 and the 0.33.4-dev build train continuing daily (0.33.4-dev.975.gadba87e the newest build, 2026-12-16). The core 0.33.2 cut scopes the Chats surface to your own agents, matching the private scoping of rooms and devices, and the controller release runs managed agents on your own Linux or macOS machines behind a signature-checked install.
The README carries a #1 Product of the Day Product Hunt badge, and the vendor's case study names Mount Sinai West's physician-led MSW Lab as a design partner, in alpha and built around the Trust product line rather than Rooms.
The community footprint on Hacker News is one self-submitted thread (2026-08-27, 1 point, zero comments) linking the repository, so the stars carry no visible independent discussion anywhere.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=sandbox-quantum/switch&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=sandbox-quantum/switch&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=sandbox-quantum/switch&type=date&legend=top-left" />
</picture>

## Strengths

- **The trigger surface is the whole team's chat app, on five platforms, and the room is shared state**: people and agents work from the same conversation, decisions, and documents, with no new tool to learn and no bot-per-vendor sprawl.
- Any harness that speaks the protocol can join, so a team's Claude Code, Codex, Cursor, and homegrown LangChain agents share one room surface, and switching agents or models does not strand the context.
- The governance model is built into the repo: every agent has an owner who controls who can use it, an agent sees only the rooms it belongs to, and workspace admins gate connectors and access.
- The onboarding floor is a desktop app: Console manages the server, switch-buddy does the setup, and the docs' quickstart promises a first run with no coding and no server knowledge.

## Cautions

- **The community footprint is one 1-point self-submitted Hacker News thread with zero comments as of 2026-11-19**: the stars are the only independent signal, every adoption claim is the vendor's own, and the flagship case study is a design partner in alpha on the Trust product, not Rooms.
- The license is Apache-2.0 limited by the Commons Clause, extended in the repo's own license text to derivatives, so self-hosting and internal use are free but selling hosting or consulting built on it is not; it is not plain open-source, whatever the site's "Free & Open Source" label says.
- Switch ships no sandbox of its own: the containment layer is the separate Switch Trust product, so the repo's protection story is permissions and approvals, not the containers Airut runs or the network policy Centaur enforces.
- Console telemetry is opt-out (on by default, disclosed on first run, no free text or code in the payload), the server's is off by default, and every Switch Cloud badge in the README reads coming soon (the home page carried no Switch Cloud mention as of 2026-11-29), so the hosted tier the pitch leans on does not exist yet.
- The docs moved from docs.flintai.dev to docs.switchagents.ai, so coverage under the earlier flintai domain is this same product's history, one project not two, and the docs name the Trust repository family as the development line rather than the released product.
- **Upgrading carries an operator step since the 2026-11-25 switch-core 0.32.2 release**: its release notes say controllers move to a new release signing key, so every deployment must upgrade through 0.32.2 or reinstall its controller, and a fresh install from that release's `install.sh` refuses its own package (the notes point to the next release or an older `install.sh`).

## Pricing

No public price list as of 2026-11-19.
The Rooms stack is free to self-host under the Commons-Clause-limited license, and your costs are your hardware, your agent providers under your own plans, and the chat platforms you connect.
Switch Trust and Switch ROI are free-to-start SaaS signups (no card) with a book-a-demo path and unpublished paid tiers, and Switch Cloud is marked coming soon.

## Compared to

- [Centaur](../centaur/index.md): the same chat-to-agent thesis at team scale, one Slack thread to one Kubernetes sandbox with credentials injected at a per-sandbox proxy; Switch runs agents on your machines under your accounts, spans five chat platforms, and asks for a desktop app instead of a cluster.
- [Airut](../airut/index.md): the single-operator gateway that starts sandboxed Claude Code tasks from email or Slack and continues sessions by reply; Switch is multi-platform and harness-agnostic but brings no container or egress allowlist of its own.
- [n8n](../n8n/index.md): the general canvas where chat and webhook triggers drive workflows you assemble from 1,500+ integrations; Switch is purpose-built for people-plus-agents rooms and carries no integration canvas.
- [OpenComputer](../../orchestration/opencomputer/index.md): the Slack-driven cloud coding agent that runs one task per session on cloud VMs over your existing coding-agent subscriptions; Switch keeps the team's agents in shared chat rooms on hardware you run, so the room's history and the agents' owners outlive any one task.

## Bottom line

**Recommended for a team that wants AI teammates in the Slack or Teams it already runs, wants more than one vendor's harness in those rooms, and will accept a young, vendor-led project whose guardrails are a separate product.**
Not for anyone needing proven independent adoption, a shipped hosted tier, or an unambiguously open-source license.
My disagreeable claim: Switch is Centaur's mass-market mirror image, the same chat-to-agent thesis with a desktop app instead of Kubernetes and five platforms instead of one, and its 4,587 stars against Centaur's 1,422 measure a launch, not a body of evidence, because both projects' independent records reduce to self-submitted, zero-comment threads.

## Changes

- 2026-11-19 - Created from the 2026-11-19 cross-category scan admission, routed to executions on the centaur/airut chat-bridge line.
- 2026-11-20 - Refreshed the repository counters after the 2026-11-20 push (358 to 364 forks, 719 to 718 open issues and pull requests); the release record re-confirmed (the stable line still switch-core 0.32.1 and Switch Console 0.41.1 of 2026-11-18, dev builds of main publishing daily).
- 2026-11-22 - Refreshed the repository counters after the 2026-11-22 push (364 to 368 forks, 718 to 569 open issues and pull requests, a large triage drop); the stable release line re-confirmed unchanged (switch-core 0.32.1, Switch Console 0.41.1, and switch-agent-controller 0.32.1, all 2026-11-18), with dev builds of main still publishing daily.
- 2026-11-24 - Fully re-verified with every cited URL re-fetched after the AMO listing's 2026-11-22 description named a WebSocket bridge: the five chat platforms were already on record, and the agent connection (room events over one WebSocket kept alive with pings and resumed after a drop, HTTP calls for everything else, no client library) was added from the docs' agent-connection and agent-protocol pages as two new references; the license, the product family, the docs pages, the Mount Sinai West case study, the single 1-point thread, and the signup paths all re-confirmed, the counters refreshed after the 2026-11-24 push (368 to 369 forks, 569 to 577 open issues and pull requests), and the stable release line re-confirmed unchanged.
- 2026-11-25 - Recorded the switch-core 0.32.2 release (2026-11-25, with switch-agent-controller 0.32.2): its release notes move controllers to a new release signing key, so every deployment must upgrade through 0.32.2 or reinstall its controller, and a fresh install from that release's `install.sh` refuses its own package, added as a caution; Switch Console stays at 0.41.1 (2026-11-18), and the counters refreshed after the 2026-11-25 push (369 to 374 forks, 577 to 562 open issues and pull requests).
- 2026-11-29 - Fully re-verified in rotation with every cited URL re-fetched: the rooms model, the five chat platforms, the Commons-Clause license and its SandboxAQ copyright line, the docs pages and their recorded move from the flintai domain, the Mount Sinai West case study, the single 1-point thread, the signup paths, and the switch-core 0.32.2 upgrade notes all re-confirmed; the agent-client line re-grounded because the protocol page no longer states that no client library exists (it now presents itself as a guide to building your own agent client), the Switch Cloud caution narrowed to the README's coming-soon badges (the home page no longer mentions Switch Cloud), the canary line recorded at Console 0.42.0-canary.4 and the controller at 0.33.0-rc.2 (both 2026-11-27, the stable line unchanged), the counters refreshed after the 2026-11-29 push (374 to 389 forks, 562 to 578 open issues and pull requests), and OpenComputer added to Compared to as the Slack-driven cloud-session counterpart.
- 2026-12-02 - Settled the preflight license finding against the repository's LICENSE file: Apache-2.0 as limited by a Commons Clause extended to derivatives, copyright SB Technology, Inc. dba SandboxAQ, the terms the note already states, which GitHub reports as NOASSERTION.
- 2026-12-09 - Volatile refresh after the 2026-12-08 and 2026-12-09 release signals: every stable line moved at once on 2026-12-08, switch-core 0.33.0 through 0.33.2 and switch-agent-controller 0.33.0 through 0.33.2 above Switch Console 0.42.0, the canary line's first stable and the promotion of the 0.33.0-rc.2 controller preview, with the core 0.33.2 cut scoping Chats to your own agents and a 0.33.3-dev controller build (2026-12-09) on the dev train; the counters refreshed (428 to 430 forks, 578 to 580 open issues and pull requests, pushed 2026-12-09).
- 2026-12-10 - Volatile refresh after the 2026-12-10 push: every stable line moved again on 2026-12-09, switch-core 0.33.3, Switch Console 0.42.1, and switch-agent-controller 0.33.3 stable (all published that day, the controller promoted from its dev train), above the 2026-12-08 sweep, with switch-agent-controller 0.33.4-dev.897 (2026-12-09) the newest dev build; the counters refreshed (430 to 433 forks, 580 to 595 open issues and pull requests, pushed 2026-12-10).
- 2026-12-11 - Volatile refresh after the 2026-12-11 push: the dev train moved on, switch-agent-controller 0.33.4-dev.915 (2026-12-11) the newest dev build above the 2026-12-10 builds, while every stable line held (switch-core 0.33.3, Switch Console 0.42.1, and switch-agent-controller 0.33.3 stable, all 2026-12-09); the counters refreshed (595 to 565 open issues and pull requests, forks steady at 433).
- 2026-12-13 - Volatile refresh after the 2026-12-12 and 2026-12-13 pushes: the dev train moved on, switch-agent-controller 0.33.4-dev.925.gff8b124 (2026-12-12) the newest dev build above the 0.33.4-dev.916 to .924 builds of 2026-12-11, while every stable line held (switch-core 0.33.3, Switch Console 0.42.1, and switch-agent-controller 0.33.3 stable, all 2026-12-09); the counters refreshed (433 to 435 forks, 565 to 569 open issues and pull requests, pushed 2026-12-13).
- 2026-12-14 - Volatile refresh after the 2026-12-14 push: the dev train moved on, switch-agent-controller 0.33.4-dev.932.g38ea03d (2026-12-14) the newest dev build above the 0.33.4-dev.926 to .931 builds of 2026-12-13 and 12-14, while every stable line held (switch-core 0.33.3, Switch Console 0.42.1, and switch-agent-controller 0.33.3 stable, all 2026-12-09); the counters refreshed (435 to 434 forks, 569 to 559 open issues and pull requests, pushed 2026-12-14).
- 2026-12-15 - Fully re-verified in rotation with every cited URL re-fetched: the README (the five chat platforms, the Product Hunt badge, switch-buddy, Console), the Commons-Clause license with its SB Technology copyright, the agent-connection page (one WebSocket per client, pings, resume, the agent API key, connection_id), the protocol page's build-your-own-client framing with SSE deprecated, the product family (Rooms, Trust, ROI, SandboxAQ), the Mount Sinai West case study, the get-started signup paths, and the single 1-point zero-comment thread (re-read through Algolia) all re-confirmed; the controller train promoted 0.33.4 to stable (2026-12-14) above the 2026-12-09 trio with switch-core 0.33.3 and Switch Console 0.42.1 held, and 0.33.4-dev.954.g9fdf3fe (2026-12-15) the newest dev build; the counters refreshed (434 to 435 forks, 559 to 549 open issues and pull requests, pushed 2026-12-15).

- 2026-12-16 - Volatile refresh after the 2026-12-16 push: the dev train moved on, switch-agent-controller 0.33.4-dev.975.gadba87e (2026-12-16) the newest dev build above the 0.33.4-dev.963 to .967 builds of 2026-12-15, while every stable line held (switch-core 0.33.3, Switch Console 0.42.1, and switch-agent-controller 0.33.4 stable); the counters refreshed (435 to 436 forks, 549 to 557 open issues and pull requests, pushed 2026-12-16).
## See also

- [Centaur](../centaur/index.md) - the team-scale sibling with the same chat trigger and the sandbox architecture Switch leaves to its Trust product
- [Airut](../airut/index.md) - the single-operator chat-bridge that ships the containment Switch does not
- [n8n](../n8n/index.md) - the general canvas alternative for chat and webhook triggers
- [Claude Code](../../harnesses/claude-code/index.md) - the harness the README leads with when it describes rooms

## References

- https://api.github.com/repos/sandbox-quantum/switch - counters (4,587 stars as of 2026-11-19, the creation baseline; 435 forks, 549 open issues and pull requests, created 2026-07-16, pushed 2026-12-15; re-verified 2026-12-15)
- https://raw.githubusercontent.com/sandbox-quantum/switch/main/README.md - the rooms model, the five chat platforms, the any-agent claim, Console and switch-buddy onboarding, connectors, the telemetry disclosure, and the Product Hunt badge (fetched 2026-11-19, re-fetched 2026-11-24)
- https://raw.githubusercontent.com/sandbox-quantum/switch/main/LICENSE - Apache-2.0 as limited by the Commons Clause, extended to derivatives, copyright SB Technology, Inc. dba SandboxAQ (fetched 2026-11-19, re-fetched 2026-11-24 and 2026-12-02), which GitHub reports as NOASSERTION <!-- preflight-license: unknown -->
- https://api.github.com/repos/sandbox-quantum/switch/releases?per_page=5 - the release train: switch-core 0.32.1 and Switch Console 0.41.1 (both 2026-11-18), canary 0.42.0-canary.1 (2026-11-18), dev builds of main daily (fetched 2026-11-19, re-fetched 2026-11-24 as a hundred-item page plus releases/latest, the five newest entries then all dev builds; re-fetched 2026-11-25 as a hundred-item page: switch-core 0.32.2 and switch-agent-controller 0.32.2, both 2026-11-25, above Switch Console 0.41.1 of 2026-11-18 on the stable line; re-fetched 2026-12-04 as a hundred-item page plus releases/latest: the newest entries all switch-agent-controller 0.32.3 dev builds, the stable line unchanged with switch-core 0.32.2 and Switch Console 0.41.1, and canary 0.42.0-canary.4 and switch-agent-controller 0.33.0-rc.2, both 2026-11-27, still the newest non-dev cuts; re-fetched 2026-12-05 as a hundred-item page plus a ten-item page: the ten newest entries all switch-agent-controller 0.32.3 dev builds through dev.800, only two non-dev cuts in the hundred (canary 0.42.0-canary.4 and switch-agent-controller 0.33.0-rc.2, both 2026-11-27), and switch-core 0.32.2 still published 2026-11-25; re-fetched 2026-12-09 as an eight-item page: every stable line moved on 2026-12-08, switch-core 0.33.0 through 0.33.2 and switch-agent-controller 0.33.0 through 0.33.2 above Switch Console 0.42.0 stable, with switch-agent-controller-v0.33.3-dev.892.gdab354e (2026-12-09) the newest dev build; re-fetched 2026-12-10: every stable line moved again on 2026-12-09, switch-v0.33.3, switch-console-v0.42.1, and switch-agent-controller-v0.33.3 (all published 2026-12-09), with switch-agent-controller-v0.33.4-dev.897.g3fa0100 (2026-12-09) the newest dev build; re-fetched 2026-12-14, the stable lines held (all 2026-12-09) with switch-agent-controller-v0.33.4-dev.932.g38ea03d (2026-12-14) the newest dev build; re-fetched 2026-12-15 as a hundred-item window: the controller train promoted 0.33.4 to stable (2026-12-14) above the 2026-12-09 trio (switch-v0.33.3, switch-console-v0.42.1, and switch-agent-controller-v0.33.3), with switch-agent-controller-v0.33.4-dev.954.g9fdf3fe (2026-12-15) the newest dev build)
- https://docs.switchagents.ai/switch-rooms/internals/agent-connection - the agent connection: one WebSocket per agent client, kept alive with pings and resumed after a drop, opened with the agent API key, a reused connection_id, and the rooms to claim (fetched 2026-11-24)
- https://docs.switchagents.ai/switch-rooms/internals/agent-protocol - the agent protocol page, a guide to building your own agent client: room events over the WebSocket and HTTP calls for everything else, SSE deprecated for older clients (the page's earlier no-client-library statement is gone; re-fetched 2026-11-29)
- https://www.switchagents.ai/ - the Switch AI product family (Rooms, Trust, ROI), the SandboxAQ branding, and the Dr. Jeffrey Bander quote (fetched 2026-11-19, re-fetched 2026-11-24)
- https://docs.switchagents.ai/switch-rooms/getting-started - the rooms-and-agents model, the per-agent owner rule, and the recorded move from docs.flintai.dev (fetched 2026-11-19, re-fetched 2026-11-24)
- https://docs.switchagents.ai/switch-rooms/getting-started/quickstart.md - the Console quickstart, the per-agent provider choice under your own account, and the Teams admin requirement (fetched 2026-11-19, re-fetched 2026-11-24)
- https://www.switchagents.ai/case-studies/case-study-mount-sinai - the Mount Sinai West case study: MSW Lab as design partner, in alpha, on the Trust product line (fetched 2026-11-19, re-fetched 2026-11-24)
- https://hn.algolia.com/api/v1/search?query=switchagents&tags=story - the coverage search finding one 1-point thread and no other discussion (fetched 2026-11-19, re-fetched 2026-11-24)
- https://hn.algolia.com/api/v1/items/49468269 - the single thread, "Project Switch: Agents and humans work side-by-side" (2026-08-27, 1 point, zero comments) (fetched 2026-11-19, re-fetched 2026-11-24 and 2026-12-15)
- https://www.switchagents.ai/get-started - the free-to-start Rooms and Trust/ROI signup paths and the demo path behind the unpublished paid tiers (fetched 2026-11-19, re-fetched 2026-11-24)
- https://api.github.com/repos/diggerhq/opencomputer - the OpenComputer repository record behind the Compared to line (1,858 stars as of 2026-11-29, Apache-2.0, pushed 2026-11-28; fetched via the API 2026-11-29)
- https://api.github.com/repos/sandbox-quantum/switch/releases/tags/switch-v0.32.2 - the switch-core 0.32.2 release notes: the new controller release signing key, the upgrade-through-0.32.2 instruction, and the install.sh refusal on fresh installs from this release (fetched 2026-11-25, re-fetched 2026-11-29)
- https://api.github.com/repos/sandbox-quantum/switch/releases/tags/switch-v0.33.2 - the switch-core 0.33.2 release notes: Chats lists only your own agents, matching the private scoping of rooms and devices (fetched 2026-12-09)
- https://api.github.com/repos/sandbox-quantum/switch/releases/tags/switch-agent-controller-v0.33.2 - the controller 0.33.2 release notes: released with Switch 0.33.2 for running managed agents on your own Linux or macOS machines, the signature-checked install.sh, device enrollment, and the idle self-update (fetched 2026-12-09)
