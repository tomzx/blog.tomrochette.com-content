---
title: JetBrains Air
created: 2026-09-12
updated: 2026-12-27
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, orchestration, parallel-agents, jetbrains, agentic-development-environment]
readability: 3
audience_notes: >
  Engineers with a JetBrains AI subscription deciding whether to run parallel agent tasks in Air instead of a third-party orchestrator.
  Assumes you know what a git worktree and a container-isolated task are.
---

JetBrains Air is a standalone desktop (and organization-web) application from JetBrains that runs Codex, Claude Agent, Gemini CLI, and Junie as independent parallel task loops, each isolated in a git worktree, Docker container, or cloud environment.

**Air is JetBrains conceding that the agentic workflow layer is a product category distinct from the IDE: it is a task orchestrator that belongs next to Conductor and Superset rather than in Surfaces, because the IDE stays a separate application by JetBrains' own design, and the orchestrator itself is sold as a subscription feature rather than a product.**

## What it is

A standalone desktop app for macOS, Windows, and Linux, plus a web version at air.jetbrains.cloud that is currently organization-only, tagged "Multitask with agents, stay in control" and called an Agentic Development Environment.
Each task picks one of four run environments: local workspace (no isolation), git worktree, Docker container, or JetBrains-managed cloud, with changes landing on an `air/<task>` branch for review and apply.
Workspaces scope sessions, git state, and tools to a single project, and review is language-aware, with IntelliJ-powered Java and Kotlin code intelligence since July 2026.
Built-in agents are Codex, Claude Agent, Gemini CLI, and Junie, and any ACP-compatible agent can be added (GitHub Copilot, OpenCode, and 17 more at introduction, including local models via Ollama).
**The division of labor is JetBrains' own FAQ line: "Air handles the agent-powered development; your IDE handles the rest", with an Open In IDE action bridging the two.**

## Status

Active, public preview.
The last verifiable release remains 262.834.41 (2026-09-11), on a roughly monthly cadence since January 2026; it removed the git-repository requirement (tasks can now run in any folder), added task list density and grouping controls, notification sounds, and agent interaction with website previews.
**As of 2026-09-22 the changelog page no longer serves: air.dev/changelog redirects to a repositioned homepage that pitches Air as "one system for building software with agents" spanning a JetBrains IDE plugin, the org web, a new Air Gateway CLI, and mobile, and states Junie is now part of Air, a broader surface than the standalone desktop app this note was created around.**
Re-fetched 2026-10-08, the redirect stands with no new verifiable release, and the homepage has grown the repositioning into named surfaces: Air Teams early access, the Air Gateway CLI, Air Context semantic indexing, and a mobile client marked coming soon, with cloud runs described as already available for some customers in IDEs and the browser ahead of a gradual rollout.
Re-fetched 2026-10-12, the redirect still stands with no changelog and no new verifiable release, and the homepage's supported-agent roster has widened past the launch four: Claude Agent, Codex, Junie, Copilot, and OpenCode are now named beside "any you can connect via ACP", still under the same subscription bundle (homepage, as of 2026-10-12).
Re-fetched 2026-10-27, the redirect still stands with no changelog and no new verifiable release, so 262.834.41 (2026-09-11) remains the last.
Re-fetched 2026-11-19, the redirect and the help-site changelog both stand with no new verifiable release, so 262.834.41 (2026-09-11) remains the last.
Re-fetched 2026-11-13, the standalone air.dev domain itself now redirects to www.jetbrains.com/air/, and the changelog resurfaced on the help site (www.jetbrains.com/help/air/changelog.html) repurposed as a weekly Air Governance console changelog through the week of November 8, 2026 with no desktop version numbers, so it does not re-ground the release line and 262.834.41 (2026-09-11) still stands as the last verifiable desktop release; the run-environments help page now redirects to air-teams-editor.html, moving the isolation model into the Air Teams editor documentation.
Milestones: Codex support January 19, Gemini CLI and Junie with the Agent Review chain March 5, public preview March 9, Linux June 2, Windows June 29, ACP agents and Java/Kotlin intelligence July 15.
Cloud execution, called tech preview at launch, has since shipped as documented cloud tasks, automations, and the org web version, governed through JetBrains Central Console, though the marketing homepage still files cloud and automations under "what's coming" as of 2026-09-18, so org-only availability runs ahead of the public pitch.
**The community footprint is thin: Algolia lists exactly three "JetBrains Air" stories (26 points with 1 comment, 6 points, and 3 points), the June submission links to a Google-ads-tagged air.dev URL, and the December 2025 story about JetBrains abandoning Fleet for Air drew 3 points and 1 comment, a signal in a market where peers launch to 100+ point threads.**
Re-fetched 2026-12-22, the help-site changelog's weekly console entries now run through December 13, 2026, still carrying no desktop version numbers, so 262.834.41 (2026-09-11) remains the last verifiable desktop release.

## Strengths

- The isolation menu is the deepest in the category: worktree, Docker, or cloud per task, with `.air/worktree.json` and `.air/docker.json` for setup, teardown, and environment.
- One JetBrains AI Pro or Ultimate subscription unlocks all four agent families, the only bundled deal in this category.
- Agent Review, one agent reviewing another's diff, is built in and configurable per review.
- Organization governance is real: admins set agent, cloud, and credit policy in JetBrains Central Console, which no peer at this table offers.

## Cautions

- Preview churn with sharp edges: Claude Agent in Docker refuses subscription credentials and requires Anthropic API billing, BYOK works only for local tasks, and Gemini CLI is temporarily unavailable for cloud tasks (docs re-checked 2026-09-18, with the Gemini cloud note still dated 18 August 2026; homepage checked 2026-09-18).
- Cloud tasks always spend JetBrains AI credits, the metering the [Junie](../../harnesses/junie/index.md) note already found thin for subscription-only users.
- The web version and org features require a JetBrains Central Console organization, and JetBrains AI Free and AI Enterprise are not supported at all.
- Proprietary client, vendor-run cloud, and a community footprint that is a fraction of any peer's, so there is no exit path and little independent signal on quality.

## Pricing

No standalone price: sign in with a JetBrains AI Pro or Ultimate subscription and all supported agents are included at no additional cost, as of 2026-09-12.
AI Free and AI Enterprise are explicitly not supported, and trials cannot be activated from Air.
BYOK keys (Anthropic, OpenAI, Google) take priority when configured, and you can also bring your own Codex (ChatGPT Plus, Pro, or Team) and Gemini subscriptions.
The exception that defines the model: cloud tasks always run agents on JetBrains AI credits, whatever you connected locally.

## Compared to

- [Conductor](../conductor/index.md): the polished closed-source Mac orchestrator with Vercel cloud sandboxes; choose Conductor for four-harness breadth and founder velocity, Air for subscription economics and IntelliJ-grade code intelligence.
- [Superset](../superset/index.md): source-available, agent-agnostic, free local core; choose Superset to avoid vendor metering entirely, Air when the AI Pro seat is already paid.
- [Happy Coder](../happy-coder/index.md): the pure thin client for phone access to sessions you already run; Air is the opposite bet, a first-party stack from isolation to org policy.

## Bottom line

**Recommended for JetBrains-first engineers and teams already paying for AI Pro or Ultimate who want parallel agent tasks with real isolation choices and organization governance.**
Not for open-client requirements, AI Free or AI Enterprise subscribers, or anyone unwilling to route cloud work through JetBrains credits.
My disagreeable claim: the isolation-plus-oversight bundle Air sells is now table stakes that Conductor, Superset, and Emdash all ship on your own subscriptions, so Air's real product is the subscription tie-in rather than the orchestrator, and I expect the orchestrator to be judged against that bar.

## Changes

- 2026-09-12 - Created in the Orchestration category from the same-day entrant resolution, placed there rather than Surfaces.
- 2026-09-13 - Re-verified the subscription bundling claims on air.dev and noted the homepage still presents cloud and automations as upcoming while the docs ship them for organizations.
- 2026-09-16 - Recorded release 262.834.41 (September 11), which removed the git-repository requirement, and refreshed the release, docs-check, and thin-HN-footprint dates.
- 2026-09-22 - Recorded the air.dev repositioning: the changelog page now redirects to a homepage pitching Air as one system across IDE plugin, org web, Gateway CLI, and mobile, with Junie absorbed, and 262.834.41 remains the last verifiable release.
- 2026-09-27 - Linked the Agentic Development Environment Landscape tracker, the mid-2026 snapshot whose incumbent analysis is Air.
- 2026-10-08 - Re-verified the changelog redirect and recorded the repositioned homepage's named surfaces (Air Teams early access, Air Gateway, Air Context, mobile coming soon) with 262.834.41 still the last verifiable release.
- 2026-10-12 - Recorded the homepage's widened supported-agent roster (Copilot and OpenCode now named beside the launch four, plus ACP) with the changelog still redirected and 262.834.41 still the last verifiable release.
- 2026-10-27 - Re-verified in rotation: all cited sources re-fetched and live (air.dev, the changelog URL still redirected to the repositioned homepage, four help pages, the launch post, HN); 262.834.41 (2026-09-11) still the last verifiable release.
- 2026-11-04 - Re-verified in rotation: all cited sources re-fetched and live; three help pages renamed upstream (execution-environments to run-environments, cloud-tasks to tasks, set-up to set-up-air-teams) and the reference list moved to the new canonical paths; the changelog still redirects and 262.834.41 (2026-09-11) remains the last verifiable release.
- 2026-11-13 - Rotation re-verification (every cited URL re-fetched live); air.dev itself began redirecting to www.jetbrains.com/air/, the changelog resurfaced on the help site repurposed as a weekly Air Governance console changelog with no desktop version numbers, and the run-environments page moved to air-teams-editor.html, all recorded in Status and References, with 262.834.41 (2026-09-11) still the last verifiable desktop release.
- 2026-11-19 - Rotation re-verification: every cited URL re-fetched live (air.dev and its redirect to jetbrains.com/air, the help-site changelog and four help pages, the launch post, the HN search and thread); no new verifiable release, 262.834.41 (2026-09-11) remains the last.
- 2026-11-29 - Re-verified in rotation: every cited URL re-fetched live, no factual drift.

- 2026-12-12 - Rotation re-verified: the five help pages and the launch post re-fetched live; the help-site changelog now runs weekly console entries through December 6, 2026 still carrying no desktop version numbers, so 262.834.41 (2026-09-11) remains the last verifiable release, no factual drift.
- 2026-12-22 - Rotation re-verified: every cited URL re-fetched live; the help-site changelog's weekly console entries now run through December 13, 2026 with no desktop version numbers, so 262.834.41 (2026-09-11) remains the last verifiable release.

- 2026-12-27 - Rotation re-verified: every cited URL re-fetched live; the site-page record stands unchanged.

## See also

- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the mid-2026 landscape piece whose incumbent-leader analysis is JetBrains Air
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [JetBrains IDEs](../../surfaces/jetbrains/index.md) - the IDE-family sibling in Surfaces, deliberately a different category from Air
- [Junie](../../harnesses/junie/index.md) - the bundled JetBrains agent Air drives alongside its rivals
- [Six Months with OpenChamber](../../../six-months-with-openchamber/index.md) - scheduled sessions, the non-interactive complement to Air's parallel dispatch

## References

- https://air.dev/ - product claims, supported agents, isolation options, FAQ, and pricing terms, as of 2026-09-18, re-fetched 2026-10-08 with the Air Teams, Gateway, Air Context, and mobile surfaces now named on the homepage
- https://air.dev/ - product claims, supported agents, isolation options, FAQ, and pricing terms, as of 2026-09-18, re-fetched 2026-10-08 with the Air Teams, Gateway, Air Context, and mobile surfaces now named on the homepage; re-fetched 2026-11-13, when the domain itself began redirecting to www.jetbrains.com/air/
- https://air.dev/changelog - version 262.834.41 (2026-09-11), platform dates, ACP support, and feature history, fetched 2026-09-18; fetched again 2026-09-22, when the URL redirected to the repositioned homepage; re-fetched 2026-10-08 with the redirect unchanged and 262.834.41 still the last verifiable release; re-fetched 2026-11-13, when the domain began redirecting to www.jetbrains.com/air/
- https://www.jetbrains.com/help/air/changelog.html - the changelog's new help-site home (fetched 2026-11-13): a weekly Air Governance console changelog, carrying no desktop version numbers; re-fetched 2026-12-26 with the weekly entries through December 20, 2026
- https://www.jetbrains.com/help/air/run-environments.html - the four run environments and the isolation model, as of 2026-08-18; re-fetched 2026-11-13, when the page began redirecting to air-teams-editor.html (the isolation model now lives in the Air Teams editor documentation)
- https://www.jetbrains.com/help/air/supported-agents.html - the agent and provider-account matrix, as of 2026-08-25
- https://www.jetbrains.com/help/air/tasks.html - cloud tasks, the org web version, lifecycle, and credits, as of 2026-08-20 (canonical path since the page's 2026-11-04 rename from cloud-tasks.html)
- https://www.jetbrains.com/help/air/set-up-air-teams.html - desktop platforms, org setup, and Central Console governance, as of 2026-09-10 (canonical path since the page's 2026-11-04 rename from set-up.html)
- https://blog.jetbrains.com/air/2026/03/air-launches-as-public-preview-a-new-wave-of-dev-tooling-built-on-26-years-of-experience/ - the March 2026 public-preview announcement by Nik Tkachev
- https://hn.algolia.com/api/v1/search?query=%22JetBrains+Air%22&tags=story - the three HN stories and their thin footprint, queried 2026-09-18
- https://hn.algolia.com/api/v1/items/46350939 - the Fleet-abandonment story (2025-12-22, 3 points, 1 comment)
