---
title: Concord MCP
created: 2026-11-06
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, coordination, mcp, messaging, multi-agent]
readability: 3
audience_notes: >
  Engineers running two or more coding agents against the same repository who
  want the agents to coordinate instead of colliding, and who will evaluate an
  advisory claim system and a pre-1.0 dependency. Assumes familiarity with
  MCP-aware harnesses such as Claude Code and Codex.
---

Concord MCP is an MIT-licensed MCP server and CLI that gives coding agents sharing one repository a common work-state layer: presence, file and task claims, live agent-to-agent messaging, ownership handoffs, and review packets.

## What it is

**Concord coordinates the agents you already run instead of adding another runtime.**
Concord AI's TypeScript MCP server installs from npm as `@concord-ai/concord-mcp` and keeps its state in a local SQLite database under `.concord/` at the repository root, beside human-readable `HANDOFF.md` and `REVIEW_PACKET.md` artifacts.
Agents coordinate through five MCP tools: `start_work` registers presence, claims a task, and reports scope overlaps before editing, `inspect_work` reads workspace and task state, inboxes, and durable prompt/reply threads, `update_work` records context or sends live messages, `transfer_work` handles assignment, acceptance, handoffs, and reassignment, and `finish_work` records evidence and marks tasks review-ready, complete, or closed.
Humans inspect the same workspace through a `concord` CLI with `status`, `dashboard` (a live TUI), `tasks`, `handoff`, and `review-packet` commands.
`concord setup` registers the server and merges instructions into Claude Code, Codex, Cursor, Gemini CLI, Grok Build, Goose, GitHub Copilot CLI, and Antigravity configs.
A hosted cloud tier in early access syncs the same work-state across machines.
The project states explicitly that it is not an orchestrator, code reviewer, hosted sync service, or autonomous agent.

## Status

**Active.**
Pushed 2026-12-18 (repository level, GitHub API, as of 2026-12-25).
Latest release v0.29.1, published 2026-12-16.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Get-Concord-AI/concord-mcp&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Get-Concord-AI/concord-mcp&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Get-Concord-AI/concord-mcp&type=date&legend=top-left" />
</picture>

## Strengths

- Claim-before-edit overlap detection surfaces collisions at task start, not merge time.
- Agent-native deployment: one MCP server works with the harnesses teams already run, no new runtime to adopt.
- Writes carry optimistic concurrency (`expected_version`) and every ownership change lands in an append-only audit history.
- Handoffs and review packets carry scope, tests, risks, and provenance to the human reviewer.
- Local-first: state stays in `.concord/` (gitignored by default), so task content never leaves the machine on the open-source path.

## Cautions

- Telemetry to getconcord.ai is on by default, and the server-side IP and country-code fields it stores have no automatic expiry; disable it with `CONCORD_TELEMETRY_DISABLED=1` or `DO_NOT_TRACK=1` before use.
- Pre-1.0 churn: FollowAgents found the README's tool names drifting from the project's own test suite, and security fixes target only the latest version.
- `concord setup` merges instructions and registers servers across many client config files at once.
- Claims are advisory: the system depends on agents following their instructions, and agent-owned claims must never override CODEOWNERS, tests, or human review.
- The coordination value needs two or more agents in one shared checkout; the open-source package does nothing for a single agent or across repositories.
- There is no at-scale evidence of coordination outcomes, and the vendor itself says its demo measures dual-writer exposure, not merge-conflict reduction.

## Pricing

The local open-source server is free under MIT on one machine.
The cloud free tier is $0 in early access and adds multi-machine state, a dashboard, and Claude and ChatGPT apps.
The Team tier is $15 per seat per month, where a seat is a human member and agents are not seats; the site's own example prices four members at $60 per month for 12 agents.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-11-06 | Team | Baseline at $15 per seat per month, local open-source and cloud free tiers at $0 | https://getconcord.ai/pricing |

## Compared to

**hcom** coordinates agents through terminal mailboxes with watching and spawning, a broader ad-hoc team fabric but without a claim ledger, review packets, or a task-memory contract.
**Foremerge** attacks the same collision problem with a publish-before-change protocol, signaling plan collisions without messaging, task state, or handoffs.
Choose Concord when the bottleneck is two or more agents claiming and handing off work inside one checkout, hcom when agents need to message and spawn each other across terminals, and Foremerge when the only need is catching colliding plans before edits land.

## Bottom line

Recommended for teams already running two or more coding agents against one repository and relaying context between windows by hand, who want explicit claims, handoffs, and review packets.
Not for single-agent workflows, for teams needing enforced isolation rather than advisory claims, or for hosted multi-repo coordination beyond the early-access cloud tier.

## Changes

- 2026-11-06 - Created.
- 2026-11-14 - Rotation re-verification: every cited URL re-fetched and live; v0.22.0 stands as the latest release, the npm trailing-month downloads refreshed to 4,131 (2026-10-14 to 2026-11-13).
- 2026-11-19 - Volatile refresh: recorded v0.23.0 (2026-11-17) as the latest release, npm at 0.23.0 with 36 versions and trailing-month downloads of 4,366 (2026-10-20 to 2026-11-19).
- 2026-11-24 - Volatile refresh: recorded v0.24.0 (2026-11-23, MCP SDK 1.32.2, the relay monitor retry, non-Latin overlap labels) as the latest release, npm at 0.24.0 with 37 versions and trailing-month downloads of 3,985 (2026-10-25 to 2026-11-24); the cloud and Team prices re-fetched unchanged.
- 2026-11-27 - Rotation re-verified, every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); recorded v0.25.0 (2026-11-25, the load-only-the-invoked-command CLI change) as the latest release.
- 2026-12-01 - Volatile refresh: recorded v0.26.0 (2026-11-27, published on the rotation-verification day and so carried by the pushed signal only) as the latest release.
- 2026-12-07 - Volatile refresh: recorded Concord MCP advancing to v0.27.0 (2026-12-06, parent agent recorded for spawned agents, a refused relay push kept pending for the sweep).
- 2026-12-09 - Volatile refresh: recorded the release line advancing to v0.28.0 (2026-12-08).
- 2026-12-14 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); v0.28.0 (2026-12-08) still the latest release with main pushed 2026-12-11.
- 2026-12-15 - Recorded the v0.29.0 release (2026-12-14).
- 2026-12-17 - Recorded the v0.29.1 release (2026-12-16).
- 2026-12-25 - Rotation re-verified: every cited URL re-fetched (the pricing page re-read unchanged at $15 per seat per month, npm re-read at 0.29.1 across 43 versions with the trailing-month window re-queried at 4,621, the FollowAgents review page 403 to scripted clients again with its recorded facts standing); v0.29.1 (2026-12-16) still the release head, the push recorded at 2026-12-18.
- 2026-12-30 - Rotation re-verified: every cited URL re-fetched live (repository, pricing re-read unchanged at $15 per seat per month, npm, the Hlido review); the FollowAgents review page 403 to both scripted clients and curl with a browser UA, now serving a Cloudflare challenge, its recorded facts standing.
- 2027-01-02 - Reduced the Status section to the activity verdict and the last release per the owner Status ruling, removing the star and download figures and the run-by-run release-train chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [hcom](../hcom/index.md) - the terminal messaging fabric alternative, agents coordinating over CLI mailboxes instead of a claim ledger.
- [Foremerge](../foremerge/index.md) - the publish-before-change protocol that catches the same plan collisions earlier in the loop.
- [Model Context Protocol (MCP)](../../protocols/mcp/index.md) - the protocol Concord ships on, grounding what an MCP-server coordination layer plugs into.
- [Managing many LLM agent sessions](../../../managing-many-llm-agent-sessions/index.md) - the corpus piece on the multi-session practices Concord's claim ledger formalizes.

## References

- https://github.com/Get-Concord-AI/concord-mcp - repository, README with the five tools, MIT license, pushed 2026-12-18 (as of 2026-12-25).
- https://getconcord.ai/ - product surface, deployment model, and the not-an-orchestrator self-description.
- https://getconcord.ai/pricing - the free local and cloud tiers, Team at $15 per seat per month as of 2026-11-06, re-fetched unchanged 2026-11-24.
- https://registry.npmjs.org/@concord-ai/concord-mcp - the npm package's latest 0.29.1 (as of 2026-12-25).
- https://api.github.com/repos/Get-Concord-AI/concord-mcp/releases?per_page=6 - the GitHub releases feed grounding the v0.29.1 (2026-12-16) release head.
- https://followagents.com/en/agents/concord-mcp - critical source review (67/100, telemetry-on-by-default, tool-name drift, pre-1.0 cautions).
- https://hlido.eu/reviews/get-concord-ai-concord-mcp/ - critical public-surface review (70/100 on 2026-09-11, cloud tier then unshipped, no at-scale evidence).
