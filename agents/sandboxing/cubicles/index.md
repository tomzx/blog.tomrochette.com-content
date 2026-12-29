---
title: Cubicles
created: 2026-12-29
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, sandboxing, hosted, desktop, linux]
readability: 3
audience_notes: >
  For engineers choosing where a long-lived personal or client-work agent should
  live, comparing always-on cloud desktops against headless sandboxes and
  per-second VM APIs; assumes familiarity with hosted-sandbox conventions.
---

Cubicles rents always-on cloud desktop computers to AI agents: one full Ubuntu 24.04 machine per flat monthly plan, with a browser, editor, and terminal the agent drives and the owner can watch, and the agent CLIs preinstalled.

## What it is

A proprietary hosted service (the pages name no company, only a support email, with Paddle as reseller of record) selling one computer per subscription.
Each computer is an Ubuntu 24.04 GNOME desktop in Finland, on all the time, reachable in a browser and through a REST API and MCP server; the vendor installs the latest version of OpenClaw, Hermes, Claude Code, or Codex on request, and you bring your own accounts.
Computers multiply per job (one per client or task); stopping one ends its processes and keeps its files, while the subscription continues.
The developer surface covers start, stop, exec, file read and write, and screenshots over Bearer-key REST at api.cubicles.cloud, an MCP server (Streamable HTTP) for Claude Code, Cursor, VS Code, Codex, and Claude Desktop, and commands that run as the desktop's user with passwordless sudo.

## Status

Live and selling: four plan tiers with a two-week free trial on Starter, fetched 2026-12-29, a hosted product with no published versions and no repository.
I found no Hacker News story about the product as of 2026-12-29 (searched three ways); the only same-name hit is a 2026-12-23 web-game Show HN that is unrelated, so the footprint is the site's own blog comparisons, its Discord, Telegram, and X links, and the mapped awesome list's entry.
No isolation documentation, threat model, or audit exists in the fetched pages.

## Strengths

- The always-on, signed-in desktop is a different surface than the category's headless sandboxes: browser work, GUI apps, and logins that persist between runs.
- One flat plan per computer with unmetered bandwidth keeps costs legible against per-second hosted sandboxes.
- The REST API and MCP server let coding agents drive the computer programmatically, and the docs ship in AI-readable form by design (llms.txt).

## Cautions

- The pages never name the isolation mechanism behind its own computer: no VM or container statement, no threat model, no audit.
- The pitch is an agent signed in as you, so the computer holds your actual accounts and sessions, and the API keys that drive it act as the user with no scoping documented.
- The desktop user has passwordless sudo and the boundary is the vendor's to run; there is no self-host path.
- Young and anonymous: no corporate identity published, a support email and Paddle as merchant of record, and no independent coverage found.

## Pricing

One computer per subscription, monthly or yearly (yearly costs the same as ten months), as of 2026-12-29: Starter $12/mo (2 vCPU, 4 GB, 32 GB NVMe; first 2 weeks free, one trial per person), Standard $24/mo (4 vCPU, 8 GB, 64 GB), Pro $48/mo (8 vCPU, 16 GB, 128 GB), Studio $72/mo (12 vCPU, 24 GB, 192 GB), all with up to 1 Gbps unmetered bandwidth.
Prices are before tax; Paddle adds VAT or sales tax at checkout.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-29 | Starter | Baseline at recording: $12/mo ($120/yr) with a 2-week free trial | https://cubicles.cloud/pricing |
| 2026-12-29 | Standard | Baseline at recording: $24/mo ($240/yr) | https://cubicles.cloud/pricing |
| 2026-12-29 | Pro | Baseline at recording: $48/mo ($480/yr) | https://cubicles.cloud/pricing |
| 2026-12-29 | Studio | Baseline at recording: $72/mo ($720/yr) | https://cubicles.cloud/pricing |

## Compared to

Panes is the closest surface (persistent hosted desktops), but Windows and billed per second, aimed at desktop Office rather than always-on Linux agents.
Freestyle hosts full Linux VMs behind an API with memory-inclusive cloning, for ephemeral scale rather than one persistent desk.
Clawk gives each agent a disposable VM on your own infrastructure when always-on is the problem, and Yolobox is the local-container version when the computer can be yours.

## Bottom line

Recommended for long-lived automation agents that need a desktop, persistent logins, and a screen a person can watch, priced as a subscription per computer.
Not for untrusted-code execution (the boundary is undocumented), not for self-hosters, and not for teams that need a named vendor or an audited isolation mechanism.

## Changes

- 2026-12-29 - Created.

## See also

- [Panes](../panes/index.md) - the other hosted persistent desktop, Windows and per-second where Cubicles is Ubuntu and flat-rate.
- [Freestyle](../freestyle/index.md) - hosted full Linux VMs behind an API when agents need many machines instead of one desk.
- [Clawk](../clawk/index.md) - disposable per-agent VMs on your own infrastructure, the anti-always-on.
- [Yolobox](../yolobox/index.md) - the local container with sudo and an unmounted home, when the desktop can be yours.

## References

- https://cubicles.cloud - the home page: the always-on desktop pitch, preinstalled agent CLIs, one computer per job, the Mac mini and VPS comparison.
- https://cubicles.cloud/pricing - the four tiers with specs, yearly terms, and the Paddle note, fetched 2026-12-29.
- https://cubicles.cloud/docs - the developer docs: REST API, MCP server, API keys, the sudo note, llms.txt.
- https://cubicles.cloud/service-details - Ubuntu Desktop in Finland, billing rules, stop versus cancel, agents installed at the latest version.
- https://cubicles.cloud/llms.txt - the AI-readable summary: Ubuntu 24.04 with GNOME, the API base, the Streamable HTTP MCP server.
- https://raw.githubusercontent.com/arjan/awesome-agent-sandboxes/main/README.md - the mapped source whose entry surfaced the candidate.
- https://hn.algolia.com/api/v1/search?query=cubicles.cloud&tags=story - the HN search this run: zero stories for the product across three queries.
- https://news.ycombinator.com/item?id=51021826 - the same-name web-game Show HN of 2026-12-23, fetched and excluded as unrelated.
