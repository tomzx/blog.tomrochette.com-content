---
title: AgentGrid
created: 2026-10-02
updated: 2026-12-26
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, orchestration, desktop, canvas, closed-source]
readability: 3
audience_notes: >
  Engineers who run several CLI coding agents and want them visually arranged, delegated to, and reviewed on one desktop canvas.
  Assumes you know what a coding harness session is and are comfortable with closed-source desktop software.
---

AgentGrid is a closed-source desktop app for macOS, Windows, and Linux that puts coding agents, terminals, browsers, source control, and notes as movable panes on one infinite canvas, with a master agent coordinating workers through MCP tools.

**Its bet is visual delegation: the canvas is the coordination surface, so a master agent spawning workers is something you watch, arrange, and interrupt by hand instead of configuring in YAML.**

## What it is

A commercial desktop application built by a two-person team in Vancouver (@0xPaperhead and @yagudaev), distributed as a download with a hosted pricing plan.
Each space in the title bar binds a project folder and owns a pane layout, so new agents and terminals open in the right working directory.
It supports eleven harnesses (Claude Code, Codex, OpenCode, Antigravity, Cursor, Devin, Grok, Hermes, Kimi, Pi, and Muse Code), enable-and-ordered in settings, and any pane can be an agent, terminal, source-control view, browser, or note.
Beta iPhone and Android apps follow and steer sessions away from the desk, and a standalone CLI runs a headless host the desktop app connects to.
A master (or orchestrator) agent starts workers for focused tasks through AgentGrid's MCP tools, choosing any installed harness and an optional model per role, and agent sessions can launch in their own git worktrees with concurrent launches isolated automatically.
A built-in source-control view and an agent review bot put worktree state, pull request conversations, and file diffs beside the canvas.

## Status

Active and fast-moving: the changelog reads v2.12.26 (2026-12-25) as the latest release (as of 2026-12-26), on top of near-daily releases through September into December, with mobile apps in beta and a headless standalone CLI added since this note was created.
The vendor's pricing page still serves Free $0, now stating the free tier's caps (1 project open at a time, 3 agents working at once, 1 scheduled job, 1 account per AI tool, 1 computer, no phone app), while Pro reads $49/month, a Max tier sits at $200/month with doubled voice allowances, and an Enterprise tier at custom pricing adds SSO, SCIM provisioning, observability, an audit log, and seat management; the annual billing option and the coming-soon Team tier of mid-December are no longer listed (as of 2026-12-26); the Early bird badging of November and the stated regular value of $600/year the page carried at creation are gone.
**The community footprint is the weakest part of the story: a Show HN thread from 2026-08-25 that sits at 1 point with 0 comments, no public repository, and a "1,000+ AI builders" homepage claim that only the vendor's own site corroborates (the homepage said 5,000+ when this note was created), so the traction numbers stay marketing until an independent source confirms them.**

## Strengths

- The spatial model is genuinely useful for supervision: one glance shows every running agent, terminal, and diff pane, and layouts persist per project space.
- Master/worker delegation through MCP means an agent, not just a human, can arrange and dispatch work on the canvas.
- Nine harnesses supported out of the box with per-role model choice, more than most closed competitors expose.
- Cross-platform desktop builds (macOS, Windows, Linux) where much of this category is macOS-only.
- Bring-your-own subscriptions: the app drives the Claude, ChatGPT, and other accounts you already pay for.

## Cautions

- Closed source with no public repository, so there is nothing to audit and nothing to fork if the two-person team stops shipping.
- Near-zero independent footprint: one 1-point Show HN thread and vendor-claimed community size.
- The pricing is early-adopter churn in motion: the $20/month and $192/year Early bird lines of November read $39/month and $32.50/month billed $390/year in mid-December, and the late-December read raised Pro to $49/month, dropped annual billing and the coming-soon Team tier, and added a Max tier at $200/month (as of 2026-12-26).
- Delegation runs on the vendor's MCP tool surface, so workflows built on it are AgentGrid-specific by construction.
- Pane-per-agent on an infinite canvas invites clutter faster than a board or queue UI; the product leans on your own discipline.

## Pricing

Free tier: $0 with agents on your own machine; the page now states the free tier's caps, 1 project open at a time, 3 agents working at once, 1 scheduled job, 1 account per AI tool, and 1 computer with no phone app (as of 2026-12-26; the 3-projects and 10-parallel-agents caps recorded at creation are no longer stated).
Pro: $49/month with unlimited projects, agents, and scheduled jobs, multiple accounts per agent, auto-switch at usage limits, voice features, multi-device use, and local Cua Lab VM testing included; a Max tier at $200/month doubles the voice allowances; an Enterprise tier at custom pricing adds single sign-on (SAML), SCIM provisioning, observability, an audit log, and seat management; the annual billing option and the coming-soon Team tier are no longer listed (as of 2026-12-26).
AI subscriptions and API usage are paid separately to your providers.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-02 | Free, Pro | Free $0 (3 projects, 10 parallel agents each) and Pro $16/mo billed annually ($192/yr early-adopter, regular value $600/yr) observed | https://agentgrid.sh/pricing |
| 2026-11-16 | Pro, Team | Monthly billing now $20/month (annual unchanged at $192/yr, badged Early bird, $16/mo); the stated $600/yr regular value removed; a Team tier announced at $20/seat/mo, coming soon | https://agentgrid.sh/pricing |
| 2026-12-16 | Pro, Team | Pro raised to $39/month billed monthly and $32.50/month billed $390/year annual (badged 2 months free) from $20/month and $192/year; Team repriced to $39/seat/month, same as Pro, still coming soon | https://agentgrid.sh/pricing |
| 2026-12-26 | Free, Pro, Max, Enterprise | Pro raised to $49/month from $39 with the $32.50/month annual option gone; Max introduced at $200/month with doubled voice allowances; Enterprise listed at custom pricing with SAML, SCIM, observability, and seats; the coming-soon Team tier no longer listed; Free's caps now stated as 1 project and 3 agents | https://agentgrid.sh/pricing |

## Compared to

- [Helmor](../helmor/index.md): Helmor is the open-source Apache-2.0 workbench for planning-through-shipping loops; choose it when source availability matters, AgentGrid for the canvas-first visual model.
- [Emdash](../emdash/index.md): Emdash auto-detects installed CLIs in a plain Electron app; simpler and open, but no master/worker delegation.
- [JetBrains Air](../jetbrains-air/index.md): Air is the vendor bundle play (subscription unlock, org governance); AgentGrid is the independent small-team product with a free local tier.

## Bottom line

**Recommended for engineers who think in layouts and want visible, interruptible master/worker delegation on their own desktop.**
Not for anyone who requires open source, an auditable supply chain, or pricing that will not reset when the early-adopter window closes.

## Changes

- 2026-10-02 - Created.
- 2026-10-05 - Recorded v2.9.3 (October 4) from the vendor changelog, and re-verified the pricing page serving again with unchanged tiers after the 2026-10-03 HTTP 500.
- 2026-10-08 - Recorded v2.9.5 (October 7, PR attribution and a get_pr_cost MCP tool) and re-verified the pricing page tiers unchanged.
- 2026-10-27 - Re-verified in rotation: all cited sources re-fetched and live (product site, docs, pricing, changelog, the Show HN thread); the vendor pages are client-rendered, so no fresh version or price text is extractable server-side, and the recorded claims keep their as-of dates.
- 2026-11-04 - Re-verified in rotation: all cited sources re-fetched and live (product site, docs, pricing, changelog, the Show HN thread); recorded v2.9.47 (2026-11-01) as the changelog's latest, the docs' eleven-harness list adding Hermes and Muse Code, the beta iPhone and Android apps, and the standalone headless CLI, and corrected the vendor community claim to the homepage's current 1,000+ AI builders (it read 5,000+ at creation); pricing tiers unchanged.
- 2026-11-08 - Re-verified in rotation: all cited sources re-fetched and live (product site, docs, pricing, changelog, the Show HN thread); recorded v2.9.52 as the changelog's latest with entries through 2026-11-08, the changelog's /changelog path moved to /docs/changelog (301, reference updated), and the pricing tiers re-verified unchanged server-side (Pro $16/month or $192/year).
- 2026-11-16 - Re-verified in rotation: all cited sources re-fetched and live (product site, docs, pricing, changelog, the Show HN thread); recorded v2.9.64 as the changelog's latest and the Pro pricing change (a $20/month monthly line, the $600/yr regular value removed, Early bird badging on the annual toggle, a coming-soon Team tier), with a Price history row.
- 2026-11-22 - Re-verified in rotation: all cited sources re-fetched and live (product site, docs, changelog, pricing, the Show HN thread); no factual drift, v2.9.64 (2026-11-16) still current on the closed distribution.
- 2026-12-10 - Re-verified in rotation: every cited URL re-fetched live; the no-repository record stands unchanged.
- 2026-12-16 - Re-verified in rotation: every cited URL re-fetched live; recorded v2.12.15 (2026-12-16) as the changelog's latest, up from v2.9.64 with persistent-effort Codex workers and experimental Multiplayer in the head notes, and the Pro and Team price rises, with a Price history row; the docs' eleven-harness list and the homepage's 1,000+ AI builders claim unchanged, and a sibling banner for AgentSmith (Product Hunt) on the homepage noted.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched live; the changelog rendered server-side this run and reads v2.12.16 (2026-12-16, relay-only guest sharing, canvases in database projects, basic OpenCode v2 turns, and credential masking in guest transcripts) past the recorded v2.12.15, and the pricing page rendered with Free $0 and Pro annual at $32.50/month billed $390 yearly (2 months free), the recorded tiers standing.
- 2026-12-26 - Rotation re-verified: every cited URL re-fetched live; recorded the changelog at v2.12.26 (2026-12-25) past v2.12.16 and a pricing restructure (Pro raised to $49/month, the annual option and the coming-soon Team tier dropped, Max added at $200/month, Enterprise custom), with a Price history row.

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Helmor](../helmor/index.md) - the open-source desktop workbench alternative
- [Emdash](../emdash/index.md) - the open auto-detecting Electron alternative
- [JetBrains Air](../jetbrains-air/index.md) - the vendor-bundle desktop entry
- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the tracker this category extends

## References

- https://agentgrid.sh/ - product positioning, platform support, the harness list, and the vendor's community-size claim; the AgentSmith sibling banner (Product Hunt) as of 2026-12-16
- https://agentgrid.sh/docs - the canvas, space, pane, master, and worker mental model and MCP delegation tools
- https://agentgrid.sh/pricing - the Free and Pro tiers, the early-adopter price against the stated regular value, and the BYO-subscription note, fetched 2026-10-02 and re-fetched 2026-10-05 (HTTP 500 on 2026-10-03); re-fetched 2026-11-08 with tiers unchanged (Pro $16/month or $192/year); re-fetched 2026-12-16 with Pro raised ($39/month monthly, $32.50/month billed $390/year annual) and Team at $39/seat/month; re-fetched 2026-12-26 with Pro at $49/month, Max at $200/month, and Enterprise custom, the annual option and the Team tier gone
- https://agentgrid.sh/docs/changelog - the release cadence, now serving at this path (the old /changelog path 301s here), with entries through v2.12.26 (2026-12-25) at re-verification (re-fetched 2026-12-26)
- https://news.ycombinator.com/item?id=49436219 - the 2026-08-25 Show HN thread (1 point, 0 comments), evidence of the missing community footprint
