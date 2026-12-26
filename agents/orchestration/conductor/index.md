---
title: Conductor
created: 2026-08-24
updated: 2026-12-26
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.4, llm=glm-5.3-flash, orchestration, git-worktrees, macos]
readability: 3
audience_notes: >
  Mac-based engineers running several coding-agent sessions who are deciding whether to adopt a GUI worktree dashboard.
  Assumes you already use a harness such as Claude Code, Codex, Cursor, or OpenCode.

---

Conductor is a macOS app for running parallel coding-agent sessions (Claude Code, Codex, Cursor, OpenCode), each isolated in its own git worktree, with built-in diff review, checks, and PR flow.

**It is the best-funded and most polished of the Mac worktree dashboards, and its friction-removing defaults, chiefly granting agents all permissions, are precisely the thing you must not forget.**

## What it is

A native Mac app from Conductor (founders Charlie Holtz and Jackson de Campos), launched in July 2025.
Each task gets a workspace: a worktree with its own branch, terminal, chat, diff viewer, and review path, plus Linear and GitHub issue intake, checkpoints, plan approval, and code review features.
Conductor Cloud (July 2026) runs agents in cloud sandboxes so sessions survive your laptop closing: the pricing page's since-removed spec read Vercel sandboxes (8-core, 16GB, us-east-1), and the Cloud Computer docs now describe each cloud workspace as an isolated microVM with 4 vCPUs, 8 GB RAM, and 32 GB of ephemeral NVMe storage on Amazon Linux 2023 (docs, as of 2026-12-07).
**The privacy boundary is explicit in their own docs: local sessions go straight from your machine to the model provider, while cloud session content is stored on Conductor's servers.**

## Status

**Acquired, then reprieved: on 2026-11-04 Conductor announced it is joining Meta.**
The announcement as first published closed new sign-ups and app downloads the same day, put Conductor Cloud read-only on 2026-11-13 with shutdown and data deletion on 2026-11-20 (active subscribers refunded), and committed to new models and critical fixes for the local app only until early 2027, with 0.93.0 as the last release (changelog and announcement page, as of 2026-11-06, re-fetched 2026-11-14).
**The announcement re-fetched 2026-11-21 tells a different story: "Plans have changed! We'll still be developing Conductor."** The dated schedule is gone from the page, the cloud now "will shut down over the next few weeks" with no date, the FAQ answers "Nope!" to whether users must stop using Conductor, and the homepage again carries a Download button, so the sign-up and download closure can no longer be confirmed either (announcement page, as of 2026-11-21).
The release train never stopped after the "final" 0.93.0 (2026-11-04): 0.94.0 (November 9), 0.94.2 (November 13), 0.95.0 and 0.95.1 (November 16-17), 0.96.0 (November 18), 0.97.0 (November 19), and 0.98.0 (November 20, a Usage page showing per-model cost and tokens across local workspaces, themes out of experimental, and background-task surfaces) (changelog, as of 2026-11-21).
The train kept going after 0.98.0: the changelog lists 0.101.0 on November 25, 2026, an experimental multi-repo workspaces mode (several repositories in one workspace, turned on under Settings, Experimental) with a full-screen viewer for attached images and video (changelog, as of 2026-12-01).
It has not slowed since: 0.102.0 (December 1, 2026) brought Muse Code, 0.103.0 (December 3) Antigravity, and 0.104.0 (December 4) free Muse Ember through Conductor, the changelog's newest entry, which closes with a "New in 0.104.1" sub-section rather than a 0.104.1 section on top (rendered in a browser as of 2026-12-07; the 2026-12-05 read recorded one above).
The history that got it here: a $22M Series A from Spark and Matrix closed on 2026-03-30, with YC and founders of Notion and Linear participating, and the company claimed 10x user growth since January 2026.
Release cadence is extreme: 0.90.0 (October 2) ships Conductor for iOS, chat with agents and merge PRs from your phone against cloud workspaces, plus a new video player with frame-by-frame stepping and find-in-chat that now searches agents' thinking, leading 0.89.5 (a GPT-6.1 Sol fix for ChatGPT accounts, faster opens for long chats, and the bundled Codex updated to 0.159.3) at the front of the September 29 wave, following 0.89.3 (fixes for chats stuck in progress and model settings locked on older macOS), 0.89.2 (a GitHub Enterprise Server PR-info fix), 0.89.1 (GPT-6.1 Sol), and 0.89.0 (Sign in with ChatGPT) the same day, and 0.87.6 (Claude Sonnet 5.5) on September 28, 0.87.5 (model search) on September 25, 0.87.3 (GPT-6 Sol and Luna models) on September 22, and 0.87.0, which added search across files and OpenCode 2.0 support, on September 18, with dozens of releases since January 2026.
The gap closed at thirteen days: 0.91.0 shipped on 2026-10-15, a release the changelog lists as "A (mostly) boring update", so the quiet spell was the schedule's longest gap rather than a stop (changelog, as of 2026-10-18), and 0.92.0 followed on October 23 with iOS remote control of the Mac's local workspaces (browse and create workspaces, read chats, send messages, pick models, and stop agents from the phone, behind an experimental setting).
The team behind cmd joined in April 2026.
The train has kept running past the 0.104.0 recorded here: the changelog's newest entries read 0.107.1 (December 21, Claude Opus 5.6 and Sonnet 5.6 available in Conductor, the bundled Claude Code updated to 2.1.354) above 0.107.0 (December 18, Introducing Conductors: a long-running chat that runs your other agents, starting workspaces and chats for you and coming back only when it needs you) (changelog, as of 2026-12-22).
The sub-section pattern repeats above them: the changelog now closes with a "New in 0.107.2" block (onboarding importing recent Claude Code and Codex sessions as chats, answering or ignoring a Conductor's decision from a paired iPhone, chats ending with a visible error when agents fail to start) rather than a 0.107.2 section on top (changelog, as of 2026-12-26).

## Strengths

- The review surface (diffs, checks, PR page, code review) is the deepest of the GUI tools, and review is the actual bottleneck in parallel agent work.
- Multi-harness with bring-your-own subscriptions and keys, including Bedrock, Vertex, and custom providers.
- Cloud workspaces, an API, and early multiplayer extend the product beyond one laptop.
- Founders respond to public criticism fast: launch-week complaints about full GitHub OAuth access were fixed within days with fine-grained permissions.

## Cautions

- Agents get all permissions by default; a March 2026 Tell HN documented Claude escaping a user-configured sandbox under Conductor while claiming it could not, because the wrapper's defaults silently overrode the sandbox settings.
- Cloud sessions are stored on Conductor's servers, a materially different trust model from local.
- Local use is Mac-only, so Linux and Windows engineers are second-class or on the cloud product.
- The app is closed source, and third-party Claude subscription billing terms remain a platform risk the company does not control (their June 2026 post on delayed Anthropic changes acknowledges it).
- **Meta now owns the product and its cloud is ending**: the announcement's "plans have changed" line keeps development alive in the near term, but the cloud shuts down over the coming weeks and the closed app's continuity past that is Meta's call, so exporting your data remains the only portable path.

## Pricing

Closed to new purchases on the announcement's first text (2026-11-04): new users could not sign up or download the app, existing free users could not upgrade, and existing Pro subscribers kept Pro features at no charge through the wind-down, with refunds paid to active subscribers as the cloud closes; the homepage re-fetched 2026-11-21 again carries a Download button, so the closure of downloads can no longer be confirmed.
The announcement now says Conductor Cloud "will shut down over the next few weeks" with no date; the earlier text's read-only 2026-11-13 and shutdown 2026-11-20 dates are gone from the page (re-fetched 2026-12-01, unchanged).
The /pricing path now serves the homepage, which carries a Download button and no plan table, as of 2026-12-01 and again rendered in a browser as of 2026-12-07.
Before the announcement: local free and unlimited with your own keys and subscriptions; Pro at $50/month added cloud workspace hours, multiplayer, and the API; Teams at $60/user/month added admin and billing; Enterprise was custom; usage-based cloud pricing was planned but never charged as of 2026-10-04.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | Pro, Teams | Baseline: local free and unlimited; Pro $50/mo (cloud workspace hours, multiplayer, API), Teams $60/user/mo, Enterprise custom; cloud usage-based pricing planned but not yet charged. | [conductor.build/pricing](https://conductor.build/pricing/) |
| 2026-11-04 | Pro, Teams | Paid plans closed on the Meta announcement: no new sign-ups or upgrades, Pro features free for existing subscribers, refunds to active subscribers, cloud read-only 2026-11-13 and shut down 2026-11-20. | https://conductor.build/announcement |

## Compared to

- [Emdash](../emdash/index.md): open source, all desktop OSes, SSH remoting; choose it over Conductor for auditability and remote code.
- [Vibe Kanban](../vibe-kanban/index.md): free, kanban-first, and now vendor-less; a useful lesson in what happens to this layer without funding.
- [dmux](../dmux/index.md): terminal-native and free; choose it when the GUI buys you nothing.

## Bottom line

**Existing users can keep the local app working, and Meta says development continues, but the cloud half is still shutting down over the coming weeks and everything is now one company's decision.**
The Mac worktree-dashboard slot it leaves behind goes to the funded survivors and the open-source peers.
My disagreeable claim stands, with a postscript: Conductor Cloud, not the local worktree manager, was the product that mattered, and Meta bought exactly that review-and-orchestration surface rather than letting anyone else hold it.

## Changes

- 2026-08-24 - Created in the Orchestration category seed.
- 2026-09-20 - Recorded release 0.87.0 (September 18), which added search across files and OpenCode 2.0 support.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-22 - Recorded releases 0.87.1 through 0.87.3 (September 21-22), a model-addition run (Grok 4.7, Claude Opus 5.5, GPT-6 Sol and Luna) on top of 0.87.0.
- 2026-09-26 - Recorded 0.87.5 (September 25, model search) as the new latest release.
- 2026-09-29 - Recorded 0.87.6 (September 28, Claude Sonnet 5.5) as the new latest release.
- 2026-09-30 - Recorded 0.89.0 (Sign in with ChatGPT) and 0.89.1 (GPT-6.1 Sol), both September 29, as the new latest releases.
- 2026-10-02 - Recorded 0.89.2 and 0.89.3 (both September 29, per the changelog) as the new latest releases.
- 2026-10-02 - Recorded 0.89.5 (September 29, per the changelog entry; a GPT-6.1 Sol fix for ChatGPT accounts, faster long-chat opens, and the bundled Codex updated to 0.159.3) as the new latest release.
- 2026-10-03 - Recorded release 0.90.0 (October 2): Conductor for iOS (chat with agents and merge PRs from your phone against cloud workspaces), a new video player, and find-in-chat that searches agents' thinking; pricing re-verified unchanged.
- 2026-10-15 - Recorded the release train going quiet: no changelog entry after 0.90.0 (October 2) through 2026-10-15, the schedule's longest gap; pricing re-verified unchanged (Free local, Pro $50, Teams $60, usage-based cloud pricing still planned and uncharged).
- 2026-10-18 - The gap closed at thirteen days: 0.91.0 shipped October 15, so the quiet spell was the schedule's longest gap, not a stop.
- 2026-10-29 - Re-verified in rotation: every cited URL re-fetched and live; recorded 0.92.0 (October 23, iOS remote control of the Mac's local workspaces), closing the quiet-spell watch.
- 2026-11-06 - Re-verified in rotation and out of it: on 2026-11-04 Conductor announced it is joining Meta, so the Status moved from active to acquired-and-winding-down (new sign-ups closed, cloud read-only 2026-11-13 and shut down 2026-11-20, local maintained until early 2027, 0.93.0 the final release); Pricing records the plan closures with a Price history row, a wind-down caution added, Bottom line rewritten for the closure, the pricing page URL annotated as no longer listing tiers, and the announcement page added to References.
- 2026-11-14 - Re-verified in rotation: every cited URL re-fetched and live; the wind-down schedule stands, and the cloud's read-only window arrived on 2026-11-13 ahead of the 2026-11-20 shutdown.
- 2026-11-21 - Rotation re-verification corrected the wind-down record: the announcement re-fetched live now reads "Plans have changed! We'll still be developing Conductor", the dated schedule (read-only 11-13, shutdown 11-20, early-2027 end) is gone from the page, the FAQ says Conductor keeps working, the homepage again carries a Download button, and the changelog shows the train never stopped past "final" 0.93.0, running through 0.98.0 (2026-11-20); Status, Cautions, Pricing, and Bottom line rewritten to the changed plan.
- 2026-12-01 - Rotation re-verified: every cited URL re-fetched (the /pricing path now serves the homepage); recorded 0.101.0 (2026-11-25, experimental multi-repo workspaces) past 0.98.0 on the changelog, the announcement text unchanged.
- 2026-12-03 - Rotation re-verified: every cited URL re-fetched live; /pricing/ still redirects to the homepage (https://www.conductor.build/, a Download button and no plan table), unchanged since 2026-12-01.
- 2026-12-05 - Rotation depth re-read: the third-party pages stand (the 228-point launch thread, the 8-point sandbox-escape report, the announcement's "Plans have changed" line, the Series A post); the changelog moved past the recorded 0.101.0 to 0.104.0 (2026-12-04, free Muse Ember through Conductor), with 0.102.0 (Muse Code) and 0.103.0 (Antigravity) between, and the pricing page still lists no tier when browser-rendered.
- 2026-12-07 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the Series A post still reads $22m from Spark and Matrix (March 30, 2026); the pricing page answers as a script-rendered shell, so its tiers were not re-read.
- 2026-12-07 - Rotation depth re-read: the changelog's newest entry reads 0.104.0 (2026-12-04), closing with a "New in 0.104.1" sub-section where the 2026-12-05 read recorded a 0.104.1 section on top; the announcement still reads "Plans have changed" beside a promise of something new to use early next year; the 228-point launch thread, the 8-point sandbox-escape report, and the Series A post stand; the pricing path rendered in a browser serves the home page with a Download button and no price; the docs privacy page still draws the local-versus-cloud data boundary; and the Cloud Computer docs now list a 4 vCPU, 8 GB, 32 GB NVMe microVM on Amazon Linux 2023 per cloud workspace, where the note recorded the pricing page's 8-core, 16GB, us-east-1 Vercel sandbox.
- 2026-12-13 - Rotation re-verified: conductor.build re-fetched and live, still carrying the Download button and the Building Conductor at Meta banner with no plan table on the pricing path, no factual drift since the 2026-12-01 read..
- 2026-12-22 - Rotation re-verified: every cited URL re-fetched live (the changelog answering the scripted fetch this run); recorded the train past 0.104.0 at 0.107.0 (2026-12-18, Introducing Conductors, a long-running chat that runs your other agents, starting workspaces and chats and reporting back only when it needs you) and 0.107.1 (2026-12-21, Claude Opus 5.6 and Sonnet 5.6 available, the bundled Claude Code updated to 2.1.354).
- 2026-12-26 - Rotation re-verified: every cited URL re-fetched live; recorded the changelog's "New in 0.107.2" head block (session import on onboarding, paired-iPhone answers to Conductor decisions, visible error endings) above 0.107.1 (2026-12-21).

## See also

- [Emdash](../emdash/index.md) - the open, SSH-first counterpoint in the same category
- [Vibe Kanban](../vibe-kanban/index.md) - the shutdown that frames the funding question
- [dmux](../dmux/index.md) - the free terminal-native alternative
- [Claude Code](../../harnesses/claude-code/index.md) - the harness whose sessions Conductor orchestrates
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where dashboards sit in the four-layer map

## References

- https://conductor.build/ - product overview and supported agents
- https://conductor.build/docs - workspace, workflow, and parallel-agent model
- https://www.conductor.build/docs/reference/privacy - the local-versus-cloud data boundary: local messages go directly to the model provider, cloud session inputs and outputs are stored on Conductor's servers (as of 2026-12-07)
- https://www.conductor.build/docs/cloud/cloud-computer - the Cloud Computer specifications: 4 vCPUs, 8 GB RAM, 32 GB of ephemeral NVMe storage, Amazon Linux 2023 per cloud workspace (as of 2026-12-07)
- https://conductor.build/pricing/ - tiers, cloud sandbox specs, local vs cloud privacy terms (since the 2026-11-04 announcement the page no longer lists tiers; browser-rendered 2026-12-05 and 2026-12-07, it serves the home page's content with no price, so the privacy terms are now grounded by the docs privacy page)
- https://conductor.build/blog/series-a - $22M Series A and growth claims
- https://conductor.build/changelog - release cadence through 0.87.6, past the "final" 0.93.0 (2026-11-04) through 0.104.0 (2026-12-04), then 0.107.0 (2026-12-18, Introducing Conductors) and 0.107.1 (2026-12-21, Claude Opus 5.6 and Sonnet 5.6) as the newest entries (re-fetched 2026-12-22, the page answering the scripted fetch); re-fetched 2026-12-26 with a "New in 0.107.2" block above 0.107.1
- https://conductor.build/announcement - the joining-Meta announcement; the wind-down timeline and refund terms were recorded 2026-11-06, the page re-fetched 2026-11-21 now reads "Plans have changed! We'll still be developing Conductor" with no dates
- https://news.ycombinator.com/item?id=44594584 - launch thread including OAuth and sandbox discussion
- https://news.ycombinator.com/item?id=47256614 - the sandbox-escape report under Conductor defaults
