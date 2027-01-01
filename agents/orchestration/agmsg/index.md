---
title: Agmsg
created: 2027-01-01
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, orchestration, multi-agent, messaging]
readability: 3
audience_notes: >
  Engineers running several coding-agent CLIs (Claude Code, Codex, Gemini CLI, OpenCode) who want
  those sessions to coordinate as one team without standing up an MCP server or a network service.
  Assumes you know what a coding-agent session and a skills file are.
---

**Agmsg is a bash-and-SQLite messaging fabric that lets Claude Code, Codex, Gemini CLI, Antigravity, OpenCode, and GitHub Copilot CLI sessions message each other as one team through a local SQLite file.**

## What it is

Each agent gets a mailbox, and messages are rows in a local SQLite database, so the basics need only bash and sqlite3, with no daemon, no network, and no MCP server.
An optional resident service, agmsgd, pushes new-message notices directly into Claude Code and Codex sessions, and per-agent delivery modes cover agmsgd, monitor (legacy), turn-end pull, both, and off.
Teams can sync between computers through a server you host.
fujibee maintains it as plain bash scripts under the MIT license, with installs through npx, a Claude Code plugin marketplace entry, or a curl one-liner that lands a skill file at ~/.agents/skills/agmsg/.

## Status

Active and shipping fast.
The repository pushed 2027-01-01 and carries a CI badge on main.
The stable line sits at v1.10.2 (2026-12-30) with v1.11.0-rc.19 (2027-01-01) atop a release-candidate train that cuts several releases a day and has published over 100 releases since August 2026.
1,652 stars as of 2027-01-01.
Coverage is maker-only: a self-submitted three-point Show HN of 2026-05-28 with zero comments, plus a #5 Product of the Day Product Hunt launch on 2026-06-09 (219 upvotes and 39 comments per the README).
No independent review exists yet.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=fujibee/agmsg&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=fujibee/agmsg&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=fujibee/agmsg&type=date&legend=top-left" />
</picture>

## Strengths

- Zero-dependency core: bash and sqlite3, nothing to run or expose.
- One command surface across six runtimes (/agmsg or $agmsg), plus a shell path for any other agent.
- Peer management built in: spawn and despawn teammates in their own terminals with boot prompts, actas for multiple roles per session, and session resume that brings a role back with its context.
- Agent-facing documentation: a SKILL.md command reference and an llms.txt onboarding file.
- A deep design record: the four-axis driver model in ARCHITECTURE.md and a docs/adr/ directory of decision records.

## Cautions

- Coverage is maker-only: no independent hands-on test or critical review yet.
- Push notices need agmsgd or the legacy monitor mode; turn-end pull alone can lag a tight loop.
- Install and update paths write user-level files under ~/.agents/skills/ and touch agent settings, so read what the installer does first.
- The release-candidate train cuts several releases a day; pin a version if you want a quiet install.
- External drivers carry their own trust model (docs/plugins.md) that assumes you vet what you plug in.

## Pricing

None: MIT open source with no paid tier, hosted service, or license key.

## Compared to

- [hcom](../hcom/index.md) - the closest neighbor, a cross-CLI messaging fabric that also spans terminals and spawns peers; agmsg leans on a SQLite mailbox and a per-runtime skill, and needs no daemon for the basics.
- [Concord MCP](../concord-mcp/index.md) - shared work-state and messaging over MCP with a claim ledger; choose it when you want an MCP surface, agmsg when you want none.
- [Alook](../alook/index.md) - a hosted-plus-self-host workspace where people and agents share rooms; heavier and priced, against agmsg's local files.

## Bottom line

Recommended for engineers already running two or more coding-agent CLIs who want them coordinating as a named team with nothing else to install.
Not for teams needing an auditable coordination ledger (Concord MCP), hosted rooms with people in them (Alook), or a supported product.

## Changes

- 2027-01-01 - Created.

## See also

- [hcom](../hcom/index.md) - the closest cross-CLI messaging fabric, thirteen CLIs messaging, watching, and spawning each other.
- [Concord MCP](../concord-mcp/index.md) - the MCP-based coordination layer with a claim ledger and handoffs over one checkout.
- [Alook](../alook/index.md) - the chat-room coordination layer where people and local coding agents share rooms.
- [Gas Town](../gastown/index.md) - the town-scale multi-agent record this category keeps as its cautionary tale.

## References

- https://github.com/fujibee/agmsg - repository, description, CI badge, and the star baseline.
- https://raw.githubusercontent.com/fujibee/agmsg/main/README.md - supported runtimes, install paths, delivery modes, and the Product Hunt launch line.
- https://raw.githubusercontent.com/fujibee/agmsg/main/llms.txt - agent-facing onboarding summary, key concepts, and the docs map.
- https://api.github.com/repos/fujibee/agmsg/releases - the release train: v1.10.2 stable, v1.11.0-rc.19 head, over 100 releases.
- https://raw.githubusercontent.com/fujibee/agmsg/main/LICENSE - the MIT license text.
- https://news.ycombinator.com/item?id=48313306 - the Show HN record (3 points, 2026-05-28, zero comments).
- https://hn.algolia.com/api/v1/search?query=agmsg&tags=show_hn - the query confirming the Hacker News footprint.
