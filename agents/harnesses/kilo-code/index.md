---
title: Kilo Code
created: 2026-08-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, open-source, vscode, byok]
readability: 3
audience_notes: >
  Engineers who liked Roo Code or Cline and want to know which branch of that lineage is alive.
  Assumes you know what a VS Code extension agent is and what BYOK billing means.
---

Kilo Code is an open-source (MIT) agentic coding assistant for VS Code, JetBrains IDEs, and the terminal, born in early 2025 as a feature-merge fork of Cline and Roo Code and acquired by Anaconda on July 15, 2026.

**Kilo Code is the live continuation of the Roo-and-Cline extension lineage now folded into an enterprise Python vendor's portfolio, and the open question after that acquisition is whether extension-first users keep first-class status.**

## What it is

One MIT codebase delivered as VS Code and JetBrains extensions plus a CLI, carrying the Plan/Act discipline, approval gates, checkpoints, and rule-file conventions of its two ancestors.
The docs stack superset features on top: custom subagents (built-in ones included), MCP servers, skills with remote paths, hooks, git worktrees per task, cloud agents and tasks, and a schedule builder that compiles to raw cron.
Rules are portable: it reads AGENTS.md natively, supports `.kilocoderules`, and imports `.cursorrules` and `.windsurfrules`.
Any-model BYOK works alongside Kilo's own metered credits, with local models via Ollama or LM Studio documented.

## Status

**Active under new ownership.**
The repository shows about 27.6k stars under MIT as of 2026-10-15, most recently pushed 2027-01-01 (GitHub API, as of 2027-01-01); component tags ship on their own clocks (the stable chain's October landmark is v7.8.18, published October 26, 2026, which fixed chat-copy selection and focus in VS Code 1.143, exposed hosted cloud sessions through the local Kilo API so editors can read and drive a hosted session without ever handling its provider credentials, and pulled in DOMPurify 3.4.17, vite 7.3.7, and MCP TypeScript SDK 1.32.1 security updates, on top of the v7.8.17 no-notes bump after the v7.8.16 prerelease restricted browser links and MCP OAuth authorization URLs to HTTP(S) and fixed unsafe URL handling on Windows, on top of v7.8.15 (October 19), which made the `browser_open` permission prompt able to remember a choice as an always-allow rule for the current or all origins and listed `browser_open` in Auto-Approve settings, after v7.8.12 routed Kilo Gateway traffic through `ai-gateway.kilo.ai` by default with a `KILO_AI_GATEWAY_URL` override, and the jetbrains component riding its own train at v7.1.12, published October 22, which added project-scoped agent usage aggregation, custom auto routers, and a session host registry with a Kilo Cloud session adapter).
Since then the prerelease train ran through v7.8.20 to v7.8.25 and the JetBrains component tagged a v7.2.1-rc.1 candidate (all October 27-28), and the stable train moved to v7.8.26 (November 4, continuing a local worktree in Cloud from Agent Manager after branch validation), promoted by the v7.8.27 stable published November 5 with no notable changes, then v7.8.28 (published November 7, the CLI exposing hosted workspace profile defaults through the Session Host API: clients create an empty hosted workspace without an initial prompt and list personal and organization profiles with their default flags), which GitHub marks as a prerelease, leaving v7.8.27 and jetbrains/v7.1.12 the newest stables as of 2026-11-20 (the prerelease train has since run to v7.8.31, published November 19, whose VS Code and CLI sections move the Kilo telemetry preference to VS Code's About tab or the core telemetry API, and the JetBrains component's candidate train to v7.2.1-rc.9, published November 19, carrying native Cloud workspace diffs in the IDE diff viewer, Agent Manager pull-request status for Cloud workspaces, and the core telemetry level API). The stable train moved again through December: v7.10.0 (published December 18) promoting the v7.9.1 and v7.9.3 prerelease patches led by preserving imported cloud session history in model context when continuing a cloud session with a follow-up, then v7.11.2 (published December 22, the VS Code component stopping Kilo v1 once Kilo v2 has taken over the machine with a "You've moved to v2, please update" message) and v7.11.3 (published December 23, organization and local permission prompts in VS Code clarified so organization-required one-time approvals, organizations disabling automatic approval, and ordinary local approvals each show the right explanation), the newest on the VS Code and CLI stable train as of 2026-12-29, after the November 20 stable v7.9.0 (published December 15), promoting the v7.8.43 and v7.8.44 prereleases of December 3 and 6 with VS Code patch changes led by accepting `kilo account personal` and showing organization selection instead of an unavailable state for signed-in org-only accounts; before it, v7.8.40 (published November 27) was the newest stable, promoting the v7.8.36 permission-card change (the permission card shows zero-width and invisible format characters as literal escapes, a retried automatic approval stops when auto-approve is turned off, and auto-approve became a user-level setting) above v7.8.32 (published November 20), which promoted the v7.8.31 telemetry-preference change and adding an Agent Manager guard that stops held keys and repeated close commands from confirming worktree deletion, with jetbrains/v7.1.12 the newest JetBrains stable through November and jetbrains/v7.2.1 (published December 28, prerelease flag checked) the newest stable on the feed as of 2026-12-29, its notes led by hosted Kilo Cloud sessions in Agent Manager sharing the worktree editor chrome with local sessions, voice dictation input in the prompt, and transcript find with match highlighting (GitHub releases API).
Two prereleases ran ahead of that stable on November 26 and 27: v7.8.36 (published November 26), whose permission card shows zero-width and invisible format characters in its description, paths, commands, and diff as literal escapes, and v7.8.38 (published November 27), which lists no notable changes, both promoted into v7.8.40.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Kilo-Org/kilocode&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Kilo-Org/kilocode&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Kilo-Org/kilocode&type=date&legend=top-left" />
</picture>

Anaconda announced the acquisition on July 15, 2026 and already lists Kilo among its products; kilocode.ai redirects to kilo.ai, where the vendor positions it as an all-in-one agentic engineering platform.
On October 6, 2026 Anaconda announced new capabilities across its AI Dev Factory with Kilo as the primary AI workspace: agent swarms reaching VS Code through Kilo, a Kilo Desktop app for local AI development (500+ models, local model execution, live notebook sessions), Sign in with ChatGPT across every Kilo surface, and 13,000+ newly source-built packages ([press release](https://www.anaconda.com/press/agent-swarms-red-team-agents-ai-dev-factory)).

## Strengths

- **The broadest feature surface of any editor-native open agent in this section**: subagents, cloud tasks, scheduled runs, hooks, skills, worktrees in one install.
- AGENTS.md-first rules portability eases moving between harnesses.
- Documentation depth is unusual: hundreds of pages including troubleshooting and cost-control guides.
- A genuinely free usage path exists, not just a trial.

## Cautions

- **Popularity claims are ahead of observable evidence**: earlier README versions called it "the most popular open source coding agent", a claim gone from the README by the 2026-09-02 re-verification, though it survives in the repository description as of 2026-09-21, and its star count trails Cline and OpenCode by wide margins, so treat installs-dependent claims as marketing until independently confirmed.
- Acquisition direction risk: Anaconda sells enterprise governance, so priorities may drift from extension developers toward platform buyers.
- Brand churn during the transition (Kilo Code to Kilo, domain move) means links and guidance written before July 2026 rot fast.
- Community footprint stayed modest across five launches: the biggest thread remains the 98-point March 2025 speedrun launch, and the acquisition drew 16 points in July 2026.

## Pricing

Free and open source for individuals; model usage is billed separately via your own keys or prepaid Kilo credits.
Teams: $15/user/month adding shared agent modes, analytics, centralized billing, and shared BYOK.
Enterprise: custom SSO/OIDC/SCIM, audit logs, private gateway, SLAs.
Costs split three ways (platform plan, AI inference, cloud compute), quoted separately.
Kilo Pass, an optional monthly credit subscription (Starter $19, Pro $49, Expert $199) with up to 50% bonus credits, now sits alongside pay-as-you-go Kilo Gateway on the pricing page, as of 2026-10-11 (re-verified unchanged, most recently 2026-12-10).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09 | Teams | Baseline: individuals free and open source (BYOK or prepaid credits), Teams $15/user/mo, Enterprise custom. | [kilo.ai/pricing](https://kilo.ai/pricing) |

## Compared to

- [Roo Code](../../surfaces/roo-code/index.md): the ancestor kept here as a sunset record; where Roo pivoted away, Kilo carried the extension forward.
- [Cline](../cline/index.md): the other parent lineage, leaner and more conservative; Kilo bets on supersets, Cline on restraint.
- [Claude Code](../claude-code/index.md): the integrated-platform rival; choose Kilo when you want editor-native control on your own keys.

## Bottom line

**Recommended for engineers who want the Cline-Roo toolset with every modern agentic attachment, under MIT, in the editor they already use.**
Not for teams needing a stable multi-year vendor story right now, because ownership just changed twice in effect (product into Anaconda, brand into Kilo), and I would let the post-acquisition roadmap settle before standardizing on it.

## Changes

- 2026-08-27 - Created from the new-entrant scan, recording the Cline-Roo lineage, the Anaconda acquisition, and pricing.
- 2026-09-02 - Recorded that the README no longer carries its popularity claim.
- 2026-09-16 - Refreshed repository state (pushed 2026-09-16) and recorded the new latest release v7.7.2 (September 15).
- 2026-09-20 - Recorded the new latest release v7.7.5 (September 18).
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-22 - Recorded the v7.7.7 release (September 22) and refreshed repository state.
- 2026-09-22 - Documented the Kilo Pass credit subscription (Starter $19, Pro $49, Expert $199, up to 50% bonus credits) shown on the pricing page.
- 2026-09-24 - Recorded releases moving to v7.7.12 (September 24, prerelease) with v7.7.9 (September 23) the latest stable, and re-verified pricing unchanged.
- 2026-09-26 - Recorded releases moving to v7.8.1 (September 25), now the latest stable after the v7.8.0 prerelease, and refreshed repository state; pricing re-verified unchanged.
- 2026-10-02 - Recorded releases moving to v7.8.3 (October 1), now the latest stable after the v7.8.2 prerelease, and refreshed repository state; pricing re-verified unchanged against the live pricing page.
- 2026-10-06 - Corrected the stale harness count in the See-also matrix line.
- 2026-10-07 - Added the Kilo-Org/kilocode star history chart to the Status section.
- 2026-10-07 - Recorded the component-tag train moving to a v7.8.7 prerelease (published October 7), with v7.8.3 still the latest stable, and refreshed repository scale.
- 2026-10-08 - Recorded the v7.8.8 stable release (published October 7), now the newest stable after the v7.8.7 prerelease, with the jetbrains/v7.1.9 component on its own train, and refreshed repository scale.
- 2026-10-12 - Recorded Anaconda's October 6 AI Dev Factory announcement, which names Kilo the primary AI workspace, launches Kilo Desktop for local development, brings agent swarms to VS Code through Kilo, and adds Sign in with ChatGPT across Kilo surfaces; pricing re-verified unchanged against the live page.
- 2026-10-13 - Recorded the v7.8.9 prerelease (published October 13) following the v7.8.8 stable, and refreshed repository scale.
- 2026-10-17 - Recorded the stable train reaching v7.8.12 (published October 15, routing Kilo Gateway traffic through ai-gateway.kilo.ai by default with a KILO_AI_GATEWAY_URL override), the v7.8.13 and v7.8.14 prereleases (October 16), and the jetbrains component reaching v7.1.11 (October 16).
- 2026-10-20 - Recorded v7.8.15 as the newest stable (October 19), which added always-allow choices and an Auto-Approve listing for the browser_open permission prompt.
- 2026-10-24 - Recorded v7.8.17 as the newest stable (October 23, a no-notes bump after the v7.8.16 prerelease restricted browser and MCP OAuth URLs to HTTP(S) with Windows URL-handling fixes) and the jetbrains component reaching v7.1.12 (October 22, project-scoped usage aggregation, custom auto routers, session host registry with a Kilo Cloud adapter).
- 2026-10-27 - Recorded v7.8.18 as the newest stable (October 26): chat-copy selection and focus fixes in VS Code 1.143, hosted cloud sessions exposed through the local Kilo API without provider-credential handling, and DOMPurify, vite, and MCP TypeScript SDK security updates.
- 2026-11-01 - Rotation re-verification, re-fetching every cited reference (all live): recorded the prerelease train reaching v7.8.25 and the JetBrains component reaching a v7.2.1-rc.1 candidate (October 27-28) behind the unchanged v7.8.18 and jetbrains/v7.1.12 stables, refreshed the push date to 2026-10-31, and re-verified the pricing page with the Teams and Kilo Pass tiers unchanged.
- 2026-11-06 - Recorded the stable train moving to v7.8.27 (published November 5, no notable changes, promoting the v7.8.26 prerelease of November 4) and refreshed the push date to 2026-11-06.
- 2026-11-13 - Corrected the stable-train claim: v7.8.28 (November 7) is marked a prerelease on GitHub, so v7.8.27 and jetbrains/v7.1.12 remain the newest stables, with the JetBrains candidate train at v7.2.1-rc.3 (November 11); refreshed the push date to 2026-11-13.
- 2026-11-19 - Rotation re-verification, re-fetching every cited reference (all live): the prerelease train reached v7.8.30 (November 16) and the JetBrains candidate train v7.2.1-rc.8 (November 17) behind the unchanged v7.8.27 and jetbrains/v7.1.12 stables, and the pricing page re-verified unchanged.
- 2026-11-20 - Recorded the prerelease train reaching v7.8.31 (published November 19, the telemetry preference moving to VS Code's About tab or the core telemetry API) and the JetBrains candidate train v7.2.1-rc.9 (November 19, native Cloud workspace diffs, Agent Manager PR status for Cloud workspaces, and the core telemetry level API), behind the unchanged v7.8.27 and jetbrains/v7.1.12 stables, against the GitHub releases API.
- 2026-11-21 - Recorded v7.8.32 as the newest stable (published November 20, promoting the v7.8.31 telemetry-preference change and adding an Agent Manager guard that stops held keys and repeated close commands from confirming worktree deletion), with jetbrains/v7.1.12 still the newest JetBrains stable, against the GitHub releases API.
- 2026-11-27 - Recorded the v7.8.36 and v7.8.38 prereleases (published November 26 and 27) behind the unchanged v7.8.32 stable: the permission card escaping zero-width and invisible format characters in what it shows, then a cut with no notable changes, against the GitHub releases feed; refreshed both push dates to 2026-11-27.
- 2026-11-29 - Rotation re-verification, re-fetching every cited reference (all live): recorded v7.8.40 (published November 27) as the newest stable, promoting the v7.8.36 permission-card escaping and auto-approve changes and the empty v7.8.38 cut, with jetbrains/v7.1.12 still the newest JetBrains stable; refreshed the push date to 2026-11-29, against the GitHub releases feed.
- 2026-12-03 - Refreshed the push date to 2026-12-03 (the default branch's HEAD commit), with v7.8.40 (published 2026-11-27) still the newest release on the feed, against the GitHub API.
- 2026-12-05 - Refreshed the push date to 2026-12-05 (the default branch's HEAD commit), with v7.8.40 (published November 27) still the newest stable release on the feed, against the GitHub API.
- 2026-12-07 - Refreshed the push date to 2026-12-07 (GitHub API), with v7.8.40 still the newest release on the feed.
- 2026-12-10 - Rotation re-verification, re-fetching every cited reference (all live): the prerelease train ran to v7.8.44 (December 6) and the JetBrains candidate train to v7.2.1-rc.14 (December 3) behind the unchanged v7.8.40 (November 27) and jetbrains/v7.1.12 (October 22) stables, each tag's prerelease flag checked per the newest-stable rule; the pricing page re-verified unchanged (Teams $15, Kilo Pass Starter $19, Pro $49, Expert $199).
- 2026-12-12 - Refreshed the push date to 2026-12-12 (GitHub API), with v7.8.40 and jetbrains/v7.1.12 still the newest stables, each tag's prerelease flag checked on a feed whose newest entries are the v7.8.44 prerelease of December 6 and jetbrains/v7.2.1-rc.14 of December 3, and folded the stale mid-paragraph pushed-2026-12-09 clause into the current sentence, against the GitHub API.
- 2026-12-13 - Refreshed the push date to 2026-12-13 (GitHub API), with the feed unchanged behind the v7.8.44 prerelease of December 6 (v7.8.40 and jetbrains/v7.1.12 still the newest stables).

- 2026-12-16 - Recorded the stable train moving to v7.9.0 (published December 15, promoting the v7.8.43 and v7.8.44 prereleases of December 3 and 6, each tag's prerelease flag checked): VS Code patch changes led by accepting `kilo account personal` and showing organization selection instead of an unavailable state for signed-in org-only accounts, with jetbrains/v7.1.12 still the newest JetBrains stable behind the jetbrains/v7.2.1-rc train, and the push date refreshed to 2026-12-16 (GitHub API), against the GitHub releases API.
- 2026-12-17 - Recorded the JetBrains candidate train running jetbrains/v7.2.1-rc.10 through rc.14 (December 2-3) and jetbrains/v7.2.1-rc.15 and rc.16 (December 16), past the rc.9 candidate the note carried, with jetbrains/v7.1.12 still the newest JetBrains stable and the push date moved to 2026-12-17 (GitHub API), against the GitHub releases API.
- 2026-12-18 - Rotation re-verification, re-fetching every cited reference (all live; the light chart variant answered 403 while the dark variant answered 200 the same minute, transient): recorded the v7.9.1 and v7.9.3 prereleases (both published December 17) past the unchanged v7.9.0 stable and the JetBrains candidate train reaching rc.17 (December 17) and rc.19 (December 18) past rc.16, each tag's prerelease flag checked; pushed 2026-12-18, and the pricing page re-verified unchanged (Teams $15/user/month, Kilo Pass tiers re-read at Starter $19 and Expert $199), against the GitHub releases API and the live pricing page.
- 2026-12-19 - Recorded the v7.10.0 stable (published December 18) promoting the recorded v7.9.1 and v7.9.3 prerelease patches led by preserving imported cloud session history in model context when continuing a cloud session with a follow-up, with the JetBrains component's candidate train at jetbrains/v7.2.1-rc.19 (published December 18), against the GitHub releases API.
- 2026-12-23 - Recorded the v7.11.2 stable (published December 22, each tag's prerelease flag checked): the VS Code component stopping Kilo v1 once Kilo v2 has taken over the machine with a "You've moved to v2, please update" message, naming the jetbrains/v7.2.1-rc.17 candidate (published December 17) that sat between the recorded rc.16 and rc.19; pushed 2026-12-23, against the GitHub releases API.
- 2026-12-25 - Recorded the v7.11.3 stable (published December 23: organization and local permission prompts in VS Code clarified so organization-required one-time approvals, organizations disabling automatic approval, and ordinary local approvals each show the right explanation and keep the choices still available) and the jetbrains/v7.2.1-rc.27 candidate (published December 24: saved workspace environments exposed to hosted sessions so a create request can select a saved environment, and managed audio transcription working again); pushed 2026-12-25 (GitHub API), against the GitHub releases API.
- 2026-12-27 - Refreshed the pushed date to 2026-12-27 (GitHub API), with v7.11.3 (published December 23) still the newest stable on the feed.
- 2026-12-29 - Recorded the jetbrains/v7.2.1 stable (published December 28, prerelease flag checked: hosted Kilo Cloud sessions in Agent Manager sharing the worktree editor chrome with local sessions, voice dictation input in the prompt, transcript find with match highlighting, and JetBrains honoring organization-managed permissions, including one-time approvals, policy-aware profile selection, and organization-bound credentials) and the jetbrains/v7.2.1-rc.28 candidate (published December 26: saved Cloud environment selection when creating a Cloud workspace in the JetBrains plugin, with an explicit None choice), sweeping the Status chain head to v7.11.3 (published December 23) on the VS Code and CLI stable train with jetbrains/v7.2.1 the newest stable on the feed, and the pushed date to 2026-12-29 (GitHub API), against the GitHub releases API.
- 2027-01-01 - Refreshed the pushed date to 2027-01-01 (GitHub API), with jetbrains/v7.2.1 (published December 28) still the newest stable on the feed, against the GitHub API.

## See also

- [Roo Code](../../surfaces/roo-code/index.md) - the ancestor's sunset record, the before-picture of this note
- [Cline](../cline/index.md) - the sibling lineage that stayed independent
- [Harness Feature Matrix](../harness-feature-matrix/index.md) - where this column sits against the category's other members
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the map that places this consolidation

## References

- https://github.com/Kilo-Org/kilocode - repository scale, license, description as of 2026-10-17
- https://kilo.ai/pricing - tiers, Kilo Pass, credit model, and the Anaconda acquisition banner, as of 2026-10-12 (re-verified unchanged, most recently 2026-12-10)
- https://www.anaconda.com/press/agent-swarms-red-team-agents-ai-dev-factory - the October 6, 2026 AI Dev Factory announcement naming Kilo the primary AI workspace and launching Kilo Desktop
- https://www.anaconda.com/blog/anaconda-acquires-kilo-code - the acquisition announcement primary source
- https://news.ycombinator.com/item?id=43483802 - the launch-era community record (98 points)
- https://news.ycombinator.com/item?id=43951329 - the feature-merge origin naming Cline and Roo
- https://news.ycombinator.com/item?id=48923038 - the acquisition discussion thread
