---
title: Open-Inspect
created: 2026-11-07
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, software-factory, background-agents, self-hosted, multi-agent]
readability: 3
audience_notes: >
  Engineers who want Ramp's Inspect pattern self-hosted: background sessions from Slack, GitHub, and
  Linear that return attributed pull requests. Assumes you know what a sandbox, a GitHub App, and a team are.
---

Open-Inspect is an MIT-licensed, self-hosted background coding agent inspired by Ramp's Inspect: sessions take work from a web UI, Slack, GitHub pull requests, Linear issues, or webhooks, and return pull requests with commit attribution to the person who prompted them.

## What it is

**The Ramp-Inspect pattern published as an open system: Modal-style sandboxed sessions, multiplayer editing, per-prompt attribution, and your existing model subscriptions.**
A deployment is single-tenant by design (a Terraform guide for full infrastructure, a separate guide for local development), with each session running in a sandboxed environment carrying Node.js, Python, git, browser automation, and VS Code.
Sessions support live multiplayer collaboration, parallel sub-tasks in separate sandboxes, cron automations, and event-driven automations for GitHub events, Sentry alerts, and webhooks.
Model access rides subscriptions as well as keys: Claude by API key or a connected Claude subscription, Codex through a ChatGPT subscription, Grok through SuperGrok, or OpenCode Zen.
The project has 61 contributors and bilingual English and Chinese documentation.

## Status

Young but growing: 3,467 stars since creation on 2026-01-25, pushed 2026-12-31 (main's newest commits the 2026-12-31 batch storing workspace and scoped settings in one settings table, #2860, with the web flow choosing the authentication provider first, #2929, the over-long Modal endpoint hosts shortened with undelivered saves failed fast, #2940, and the ws and glob dependencies patched, #2941, after hiding the next run for paused automations, #2928, after the on-demand trigger batch adding {{context}} variables and a new automation form layout, #2803, after the 2026-12-29 batch suspending members removed from the GitHub organization that admitted them (#2909) beside the Terraform provider bumps and the Vercel region migration (#2927), after the e2b upgrade to 2.68.1 (#2910), after the 2026-12-28 batch adding Kimi K3.2 Flash and moving the default model to Claude Sonnet 5.6 (#2908), letting personal access tokens download session media (#2904), and pinning the sandbox toolchain (#2906), after the batch honouring the bot's own and signed review commands in the GitHub bot, #2903, after the 2026-12-27 batch letting personal access tokens edit automations (#2899) and deleting stopped EC2 sandboxes after a retention period (#2895), after the 2026-12-23 batch adding Claude Opus 5.6 and Sonnet 5.6 support, #2893, and the dependency batches already recorded), MIT, per the GitHub API as of 2026-12-31.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=open-inspect/background-agents&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=open-inspect/background-agents&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=open-inspect/background-agents&type=date&legend=top-left" />
</picture>

**There is no release train and no independent coverage: the repository publishes no GitHub release tags, so deployments track main, and a Hacker News search returns no story about it (2026-12-11, six hits, all unrelated stories).**
The missing community footprint is itself the signal this note states, and the documentation is the counterweight: the security model, getting-started, and setup guides read as production runbooks, down to credential scoping, enforcement modes, and break-glass read paths.
Main moved after the 2026-11-22 reading, with no release tag: since 2026-11-23 a personal access token can start and steer a session through the MCP server's `get_session`, `create_session`, and `send_prompt` (stopping, archiving, and pull request creation still refuse tokens), a Slack routing rule can start a session with no repository (2026-11-24), and Cloudflare Workers deploy separately from Terraform, per the changelog.
**Main's 2026-11-29 to 2026-12-02 batch (still no release tag) builds the hosted MCP series and the model layer: clients sign in with OAuth (hosted MCP, part 3 of 6) and can stop, archive, rename, and read child sessions from MCP (part 2 of 6), a new GitHub event cancels the automation run in progress and PR-event runs post a commit status, a model provider catalog with reported connection status replaces hard-coded providers (parts 1 and 2 of 8), spend is charted per day by source, Haiku 5.5 and new models arrive with retired ones removed, and the web app runs on the EC2 instance as an opt-in container, per the changelog and commit history.**
**Main's 2026-12-02 and 2026-12-03 batch (still no release tag) continues both series: a remote MCP server using each user's OAuth connection needs only its URL, the issuer and resource read from the server's own metadata (changelog, 2026-12-03), hosted MCP part 4 of 6 marks apps' tokens in Access tokens, MCP exposes cost and reliability analytics with a Reliability tab for failed turns and 30 days of spend and failures shown per automation, Claude subagent tokens count toward turn usage, and sandboxes move to agent-browser 0.45.0, per the changelog and commit history.**
**Main's 2026-12-09 batch (still no release tag) serves the hosted MCP endpoint from the web app, adds a Slack option requiring a linked GitHub account, routes pull request mentions when a team is required, shares one cleanup deadline between stop and recovery, and upgrades the Cloudflare packages for the ws advisory, per the commit history.**
**Main's 2026-12-11 to 2026-12-13 batches (still no release tag) continue the platform work: web intents that prefill the new-session form (#2820), the archive refusal reason shown in the error toast (#2826), the onboarding skill synced with the current setup guide (#2827), GPT-6.3 Astra added and the model catalog synced with models.dev (#2829), and a sandbox toolchain update carrying reference URLs (#2831), per the commit history.**
**Main's 2026-12-14 to 2026-12-15 batches (still no release tag) finish the hosted-MCP series and keep polishing the edges: sandbox images rebuilt off OpenCode 2.2.5 (#2838), the Slack experience aligned with best practices (#2830), a failed sandbox build's setup output reported (#2839), curl progress silenced in sandbox image downloads (#2842), and the modal dependency bumped to 1.7.0, per the commit history.**
**Main's 2026-12-16 batch (still no release tag) stays on the edges: a Slack session acknowledges with a reaction and puts the session link on the first plan (#2841), Fetch Metadata and Content-Type are enforced on API mutations (#2851), and the react-doctor false positives get documented and suppressed (#2854, #2856), per the commit history.**
**Main's 2026-12-18 batch (still no release tag) auto-merges queued prompts into one turn instead of leaving them queued (#2834), and the 2026-12-19 semver dependency bump follows (#2871), per the commit history.**

## Strengths

- **Sandbox credentials are scoped per session**, covering the session's granted repositories and failing closed when grants cannot be resolved, a tighter default than the installation-wide credentials most platform factories hand out.
- Per-prompt commit attribution means the pull request names the human who asked, so review authority stays with people, not the app.
- Candid single-tenant trust documentation: the guides state plainly that all users share the deployment's GitHub App installation and that teams add internal access controls, not tenant isolation.
- Automations cover the operational edges: cron jobs, GitHub events, Sentry alerts, and webhooks, which most members of this category leave to external schedulers.

## Cautions

- **No release tags exist**: a deployment tracks main, so there is no pinned, upgradeable version line.
- Single-tenant only by design, and GitLab deployments fall back to one deployment-wide PAT, a weaker credential boundary the docs admit.
- Zero independent coverage as of 2026-12-11; the evidence base is the repository and its documentation.
- The infrastructure burden is heavy: full deployments go through Terraform, GitHub Apps, and sandbox images, closer to platform engineering than to installing a CLI.
- Acceptance is human review of the attributed pull request; no built-in acceptance gate exists.

## Pricing

MIT, free, and self-hosted on your own cloud, with your model subscriptions or API keys as the running cost.
There is no hosted tier and no published prices as of 2026-11-07.

## Compared to

- [Open SWE](../open-swe/index.md) is the closest peer: LangChain's Robin needs LangSmith's Managed Deep Agents to run as-is, while Open-Inspect runs its own harness and routes your existing Claude, Codex, and Grok subscriptions.
- [SuperPlane](../superplane/index.md) owns the intake-to-PR line as a platform with confidence-gated backlog intake and durable run records; Open-Inspect is session-first and leaves confidence scoring out.
- [Fusion](../fusion/index.md) is board-first and local-node-first with per-step gates; Open-Inspect is chat-and-tracker-first and sandbox-first, with no local mode.

## Bottom line

**Recommended for a team that wants the Ramp-Inspect loop, background sessions to attributed pull requests, on its own infrastructure with per-session scoped credentials, and accepts tracking main with no release train.**
Not for multi-tenant use, which the design excludes, and not for anyone who needs third-party validation or pinned releases first.
My disagreeable claim: per-session credential scoping makes Open-Inspect the safest default in this category's platform tier, and it deserves coverage proportional to its stars.

## Changes

- 2026-11-07 - Created from the awesome-software-factories 2026-11-05 weekly sweep, clearing the bar on the Open SWE intake-to-PR line with the zero-coverage footprint recorded.
- 2026-11-08 - Corrected the HN footprint reference, which cited the search at a news.ycombinator.com API host that returns 404 (the canonical Algolia host replaces it); the pushed date refreshed to 2026-11-08 and the empty release train and zero-coverage claims re-verified.
- 2026-11-14 - Volatile re-verification: pushed date refreshed to 2026-11-14, the release list still empty, and the zero-coverage search re-run and holding; no material change.
- 2026-11-21 - Volatile re-verification: pushed date refreshed to 2026-11-21, the release list still empty, and the zero-coverage search re-run and holding; no material change.
- 2026-11-22 - Volatile re-verification: pushed date refreshed to 2026-11-22, the release list still empty, and the zero-coverage search re-run and holding; no material change.
- 2026-11-25 - Rotation re-verification: every cited URL re-fetched (repository, getting-started guide, releases API, the Ramp builders post, and the Hacker News search) with no dead source; pushed date refreshed to 2026-11-24, the release list still empty, and the zero-coverage reading holding (seven unrelated hits); recorded the unreleased 2026-11-23 and 2026-11-24 additions from the changelog: token-driven session start and steering through the MCP server, Slack routing rules that start sessions with no repository, and a separate Cloudflare Worker deploy step.
- 2026-11-29 - Volatile re-verification: pushed date refreshed to 2026-11-27, the release list still empty, and the unreleased 2026-11-25 to 2026-11-27 additions recorded from the commit history (MCP tools served from the control plane at /mcp, the first of a hosted-MCP series, a per-automation time budget override, bounded concurrent runs per automation, and cancelling an in-flight review when a new one starts); no material change.
- 2026-12-02 - Volatile re-verification: pushed date refreshed to 2026-12-02, the release list still empty, and the unreleased 2026-11-29 to 2026-12-02 additions recorded from the changelog and commit history (hosted MCP OAuth sign-in and session controls, a new GitHub event cancelling the run in progress, commit statuses from PR-event runs, a model provider catalog with connection status, spend per day by source, Haiku 5.5 and new models, the web app on EC2 as an opt-in container); no change to the loop.
- 2026-12-04 - Volatile re-verification: pushed date refreshed to 2026-12-03, the release list still empty, and the 2026-12-02 and 2026-12-03 additions recorded from the changelog and commit history (OAuth issuer and resource discovery for remote MCP servers, hosted MCP part 4 of 6, cost and reliability analytics in MCP with a Reliability tab and 30-day spend and failure views, Claude subagent tokens in turn usage, agent-browser 0.45.0 in sandboxes); no loop change.
- 2026-12-05 - Volatile re-verification: pushed date refreshed to 2026-12-04 on main's newest commit (the 2026-12-05 pushed_at a push landing off main), the release list still empty, and the 2026-12-04 additions recorded from the commit history (extra GitHub bot trigger users on top of write access, specific MCP connect errors with OAuth discovery failures logged, model providers connected by API key, a web URL returned from MCP session tools, the list of where a session can start and its models in hosted MCP part 5 of 6, and workflow actions pinned with actions.lock); no loop change.
- 2026-12-07 - Volatile re-verification: pushed date refreshed to 2026-12-07 on main's newest commit and the 2026-12-05 to 2026-12-07 additions recorded from the commit history (a review started from a review command comment in the GitHub bot, a Google Vertex AI model provider and Slack and Linear classification through model providers in the model-provider series, models filtered by connected provider, Chrome DevTools CLI beside agent-browser in the sandbox images, and two dependency bumps); the release list still empty; no loop change.
- 2026-12-09 - Volatile re-verification: pushed date refreshed to 2026-12-09 (main's newest commit the 2026-12-08 batch; the 2026-12-09 pushed_at a push landing off main), the release list still empty, and the remaining 2026-12-07 and the 2026-12-08 additions recorded from the commit history (Amazon Bedrock as a model provider in the model-provider series' seventh part, multiple repositories supported for GitHub events, the provider cleanup completed with legacy scoped OAuth removed and lazy provider auth, new OpenCode models added with retired Go models removed, connected profile tags and a member detail view, TLS and access logging required on AWS storage buckets, site-wide security headers in the web app, and Sentry regression automations run for documented issue alerts); no loop change.
- 2026-12-10 - Recorded main's 2026-12-09 batch (the hosted /mcp endpoint served from the web app, a Slack option requiring a linked GitHub account, pull-request mention routing when a team is required, one shared cleanup deadline for stop and recovery, Cloudflare packages upgraded for the ws advisory); pushed date refreshed to 2026-12-10; the release list still empty.
- 2026-12-11 - Rotation re-verification: every cited URL re-fetched (repository, getting-started guide, changelog, releases API, the Ramp builders post, and the Hacker News search) with no dead source; pushed date holding at 2026-12-10 with no main commit after the 2026-12-09 batch, the release list still empty, and the zero-coverage reading re-run and holding (six unrelated hits); no material change.
- 2026-12-13 - Volatile re-verification: pushed date refreshed to 2026-12-13 and the unreleased 2026-12-11 to 2026-12-13 additions recorded from the commit history (web intents prefilling the new-session form, the archive refusal reason shown in the error toast, the onboarding skill synced with the setup guide, GPT-6.3 Astra with the model catalog synced against models.dev, and a sandbox toolchain update carrying reference URLs); the release list still empty; no loop change.
- 2026-12-14 - Volatile re-verification: pushed date refreshed to 2026-12-14 and the unreleased 2026-12-14 additions recorded from the commit history (the local stdio MCP server removed with the hosted /mcp endpoint the remaining MCP surface, the removal the sixth and final hosted-MCP step, #2835, the OpenCode subscription placeholder seeded as already expired, #2836, and GPT-6.3 Astra enabled on the Codex harness, #2833); the release list still empty; no loop change.
- 2026-12-15 - Volatile re-verification: pushed date refreshed to 2026-12-15 and the unreleased 2026-12-14 to 2026-12-15 additions recorded from the commit history (sandbox images rebuilt off OpenCode 2.2.5, #2838, the Slack experience aligned with best practices, #2830, a failed sandbox build's setup output reported, #2839, curl progress silenced in sandbox image downloads, #2842, and the modal dependency bumped to 1.7.0, joining the 2026-12-14 hosted-MCP completion batch already recorded); the release list still empty; no loop change.
- 2026-12-17 - Volatile re-verification: pushed date refreshed to 2026-12-17 and main's 2026-12-16 batch recorded (a Slack session acknowledging with a reaction and putting the session link on the first plan, #2841, Fetch Metadata and Content-Type enforced on API mutations, #2851, and the react-doctor false positives documented and suppressed, #2854, #2856); the release list still empty; no loop change.
- 2026-12-19 - Volatile re-verification: pushed date refreshed to 2026-12-19 and main's 2026-12-18 batch recorded (queued prompts auto-merged into one turn, #2834, beside the 2026-12-19 semver dependency bump, #2871); the release list still empty; no loop change.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched (repository, getting-started guide, changelog, releases API, the Ramp builders post, and the Hacker News search) with no dead source; pushed date refreshed to 2026-12-22 and the unreleased 2026-12-21 and 2026-12-22 batches recorded from the commit history (the CodeQL alert resolutions, #2879, the OpenCode Zen and Go model sync with models.dev, #2877, the sandbox toolchain pins, #2876, and the npm dependency-group upgrades, #2891 and #2892, joining the dependency bumps already recorded); contributors refreshed to 61; the release list still empty and the zero-coverage reading re-run and holding (seven unrelated hits); no loop change.
- 2026-12-25 - Volatile re-verification: pushed date refreshed to 2026-12-24 with main's 2026-12-23 batch recorded (Claude Opus 5.6 and Sonnet 5.6 support, #2893, main's newest, after the dependency batches already recorded); the release list still empty; no loop change.
- 2026-12-28 - Volatile re-verification: recorded main's 2026-12-27 to 2026-12-28 batch (personal access tokens can edit automations, #2899, stopped EC2 sandboxes deleted after a retention period, #2895, session creation allowed sixty seconds in the web app, #2902, and the GitHub bot honouring its own and signed review commands, #2903, main's newest); pushed date refreshed to 2026-12-28; the release list still empty; no loop change.

- 2026-12-29 - Volatile re-verification: recorded the 2026-12-28 additions (Kimi K3.2 Flash added with the default model moved to Claude Sonnet 5.6, #2908, personal access tokens downloading session media, #2904, the sandbox toolchain pins, #2906, e2b upgraded to 2.68.1, #2910, main's newest, beside the terminal-iframe and changelog documentation chores #2905 and #2907, joining the bot review-command and token batches already recorded); pushed date refreshed to 2026-12-29; the release list still empty; no loop change.
- 2026-12-30 - Volatile re-verification: recorded the 2026-12-29 and 2026-12-30 additions (members suspended when removed from the GitHub organization that admitted them, #2909, on-demand automation triggers with {{context}} variables and the new form layout, #2803, and the next run hidden for paused automations, #2928, main's newest, beside the Terraform provider bumps, the Vercel region migration, and the npm group bump, #2924, #2927, #2925); pushed date refreshed to 2026-12-30; the release list still empty; no loop change.
- 2026-12-31 - Volatile re-verification: recorded the 2026-12-31 additions (workspace and scoped settings stored in one settings table, #2860, the web flow choosing the authentication provider first, #2929, the over-long Modal endpoint hosts shortened with undelivered saves failed fast, #2940, and the ws and glob dependencies patched, #2941, main's newest); pushed date refreshed to 2026-12-31; the release list still empty; no loop change.

## See also

- [Open SWE](../open-swe/index.md) - the LangChain platform peer this note's subscription-routed model is measured against
- [SuperPlane](../superplane/index.md) - the confidence-gated platform factory comparison
- [Fusion](../fusion/index.md) - the board-first, local-node comparison
- [Software Factory Feature Matrix](../software-factory-feature-matrix/index.md) - where the background-session column sits among the factories

## References

- https://github.com/open-inspect/background-agents - the README: the loop, intake surfaces, model routing, and the single-tenant security model
- https://github.com/open-inspect/background-agents/blob/main/docs/GETTING_STARTED.md - the deployment runbook: Terraform, scoped sandbox credentials, fail-closed resolution, and the GitLab PAT caveat
- https://github.com/open-inspect/background-agents/blob/main/CHANGELOG.md - the changelog entries for 2026-11-23 through 2026-11-30 and 2026-11-24 (token-driven sessions, repository-less Slack routing, the Cloudflare deploy step)
- https://api.github.com/repos/open-inspect/background-agents/releases - the empty release list grounding the no-release-train caution
- https://hn.algolia.com/api/v1/search?query=open-inspect&tags=story - the footprint scan finding no story (2026-12-23, seven unrelated hits)
- https://builders.ramp.com/post/why-we-built-our-background-agent - Ramp's Inspect post, the pattern this project replicates, with its sandbox, attribution, and multiplayer design
