---
title: Cloudroom
created: 2026-11-24
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, orchestration, cloud-agents, desktop-app, rust, apache-2.0]
readability: 3
audience_notes: >
  Engineers who already pay for Claude Code, Codex, or another coding-agent subscription and want
  agents to keep running with the laptop closed. Assumes you know what a coding-agent CLI, a Docker
  sandbox, and a reverse proxy are, and that you can judge a ten-week-old solo project's security page.
---

Cloudroom is David Ondrej's Apache-2.0 desktop app and Rust service that run coding-agent harnesses in one cloud sandbox per thread on the subscriptions you already pay for, and move a running session between your Mac and the cloud.

**Its bet is that the harness should keep its agent loop, tools, and login while a separate core owns the sandbox, the process queue, and the recorded history, which is what lets a live session teleport between your laptop and the cloud without losing its conversation.**

## What it is

The repository holds three parts: a desktop app built on bb (the surfaces member), the Rust core that runs agents in the cloud and saves their history, and the skills every Cloudroom agent ships with.
Each cloud thread gets its own sandbox with a copy of your repository and its own Git branch, and the app talks to that sandbox's core directly.
The README says 7 harnesses run this way over 4 native protocols; the harness adapters document Codex and Pi over their own protocols, Claude Code over stream JSON, and a shared ACP adapter for several others.
The docs list twelve harnesses that run in cloud threads (Claude Code, Codex, Pi Agent, OpenCode, fx, Hermes, Devin, Droid, OpenClaw, Antigravity, Kimi Code, and Agent Zero), with Cursor and Grok local only, so the README count lags the docs.
Teleport moves a parent thread between Local and Cloud with its conversation, queued messages, and work, for five harnesses (Claude Code, Codex, Pi Agent, OpenCode, and Antigravity); ignored files, running processes, terminal sessions, and browser sessions stay behind.
The app ships for Apple Silicon Macs (macOS 13 and later), Linux x64, and Windows 11, and updates itself.
You can host the core yourself on Ubuntu 24.04 with one install script, or let cloudroom.dev host the same core for you.
Model calls go from the harness straight to your own provider, so Cloudroom does not bill for tokens.

## Status

Active on a near-daily release train: gui-v167 and core-v0.1.124 both published 2026-11-25 (subagents nesting six levels deep), after gui-v166 and core-v0.1.123 on 2026-11-24 (side chats picking their own agent and model, and the Cloudroom Agent plugin keeping a plan-limited Claude Code or Codex thread going on open source models), gui-v165 and core-v0.1.122 also on 2026-11-24 (cloud agents reach Windows PCs), after v164 on 2026-11-23, v163 on 2026-11-22, v161 and v162 on 2026-11-21, v159 and v160 on 2026-11-19, and v158 on 2026-11-18, with the default branch pushed 2026-11-25 (GitHub API, as of 2026-11-25).
As of 2026-12-15 the gui line stands at gui-v203 (2026-12-15) and the core line at core-v0.1.160 (2026-12-15), per the GitHub releases feed.
As of 2026-12-17 the gui line stands at gui-v206 (2026-12-17) past gui-v204 and gui-v205 (both 2026-12-15), and the core line at core-v0.1.163 (2026-12-17) past core-v0.1.162 (2026-12-15), per the GitHub releases feed.
  As of 2026-12-14 the gui line stands at gui-v202 (2026-12-13), per the GitHub releases feed.
As of 2026-12-13 the gui line stands at gui-v201 (2026-12-13, interrupted voice recordings retryable and long clips granted more patience), per the GitHub releases feed.
Since then the train has run through gui-v179 (2026-12-01, Teleport working inside monorepos) after gui-v177 and gui-v178 (both 2026-11-30, a parent agent hearing once when a subagent goes silent, and Codex running again on Linux), with core-v0.1.134 through core-v0.1.136 (2026-11-30 to 2026-12-01), past gui-v176 and core-v0.1.133 (both 2026-11-29), past gui-v168 (2026-11-25, Cloudroom Connect listing every phone and computer connected), gui-v169 and gui-v170 (both 2026-11-26, Full Access no longer stopping Claude Code for shell-command questions, and cloud threads using the Mac's Computer Use), and gui-v171 (2026-11-27, the Director plugin that wakes on a timer and reads stopped threads) shipped beside core-v0.1.126 and core-v0.1.127 (both 2026-11-26) and core-v0.1.128 (2026-11-27, `room-cli provider models` listing Antigravity models), per the GitHub releases feed as of 2026-12-01.
The repository was created 2026-09-17 and stands at 1,841 stars with 318 forks and 82 open issues as of 2026-11-24.
It is a solo project with help: the owner accounts for 234 of the top contributors' commits against 3 for the next (GitHub API, as of 2026-12-05).
The site says Cloudroom is built by David Ondrej and a small team who previously built DeepAPI and the open-source Immortal Agents project, and that he runs a YouTube channel about AI with over 400,000 subscribers, so the launch audience is the founder's own.
The repository was first published as `davidondrej/cloudroom-core`, the path the launch comment linked, and that path now resolves to `davidondrej/cloudroom`.
**The independent record is one 2-point Hacker News story with a single comment (the submitter's own launch video link, 2026-10-17) and one third-party review that stress-tests the founder's claims and found no outside test of them.**
The home page's own headline metric, that the typical user makes 84 percent more GitHub contributions in their four weeks with Cloudroom, is the vendor's measurement.

As of 2026-12-12 Cloudroom's release line stands at gui-v200 (2026-12-11, GPT 6.3 Astra working in Cloud threads on Apple Silicon Macs, Linux x64, and Windows x64), per the GitHub releases feed.
As of 2026-12-11 the release line stands at gui-v198 (2026-12-10, cloud threads reconnecting right away and skills from the person's claude.ai syncing in), past gui-v195, per the GitHub releases feed.
As of 2026-12-19 the gui line stands at gui-v210 (2026-12-19) past gui-v207 through gui-v209 (2026-12-17 to 2026-12-18), and the core line at core-v0.1.167 (2026-12-19) past core-v0.1.164 through core-v0.1.166, per the GitHub releases feed.
As of 2026-12-20 the gui line stands at gui-v213 (2026-12-20) past gui-v211 and gui-v212 (both 2026-12-19), the core line at core-v0.1.170 (2026-12-20) past core-v0.1.169 (2026-12-19), with the default branch pushed 2026-12-20 (GitHub API), per the GitHub releases feed.
As of 2026-12-22 the gui line stands at gui-v216 (2026-12-21) and core at core-v0.1.173 (2026-12-21), per the GitHub releases feed.
As of 2026-12-23 the gui line stands at gui-v217 (2026-12-22) and the core line at core-v0.1.174 (2026-12-22), per the GitHub releases feed.

As of 2026-12-29 the gui line stands at gui-v226 (2026-12-28) and the core line at core-v0.1.183 (2026-12-28), the two trains having run past the gui-v217 and core-v0.1.174 pair recorded here through gui-v225 and core-v0.1.182 (both 2026-12-27), per the GitHub releases feed.
As of 2026-12-31 the gui head reads gui-v229 (2026-12-30) past gui-v226 (2026-12-28) recorded here and the core line stands at core-v0.1.186 (2026-12-30) (GitHub releases feed).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=davidondrej/cloudroom&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=davidondrej/cloudroom&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=davidondrej/cloudroom&type=date&legend=top-left" />
</picture>

As of 2026-12-03 the gui train has run on to gui-v180 (2026-12-01, one Cloud setup per team or repo), gui-v181, gui-v182, and gui-v183 (all 2026-12-02: slash commands opening controls, long chats opening without freezing, and Cloud threads waking up quicker), with core-v0.1.137 (2026-12-01, Hermes running more reliably in Cloud) through core-v0.1.140 (2026-12-02) beside them, per the GitHub releases feed.
As of 2026-12-05 the gui train has run on to gui-v184 (2026-12-03) and gui-v185, gui-v186, and gui-v187 (all 2026-12-04, Antigravity error cards explaining Google outages and paused accounts, then a sign-in button in the chat when a Cloud Claude Code login stops mid-thread, with Hermes offering sign-in or a pasted API key in the chat), with core-v0.1.141 and core-v0.1.142 (both 2026-12-03) through core-v0.1.144 (2026-12-04) beside them, per the GitHub releases feed.
As of 2026-12-07 the latest release is gui-v192 (2026-12-06, turning on the Director starts a short tour and it can offer to take over the thread), with core at core-v0.1.149 (2026-12-06).
As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) with gui-v221 (2026-12-25) the gui head with core at core-v0.1.178 (2026-12-25), both past the gui-v192 and core-v0.1.149 the Status carried (GitHub API).
As of 2026-12-26 the gui head reads gui-v222 (2026-12-25) with core still at core-v0.1.178 (GitHub API).
As of 2026-12-27 the gui head reads gui-v224 (2026-12-26) past gui-v223 and the core line stands at core-v0.1.181 (2026-12-26) (GitHub releases feed).
As of 2026-12-28 the gui head reads gui-v225 (2026-12-27) past gui-v224 (2026-12-26) and the core line stands at core-v0.1.182 (2026-12-27) (GitHub releases feed).

## Strengths

- **Teleport is the feature no peer in this category has**: a thread starts on your Mac, moves to a cloud sandbox before you close the lid, and comes back, keeping its chat, model, and reasoning level.
- The harness keeps its own login and calls its provider directly, so there is no model markup and no second inference bill.
- The core is self-hostable from the same open-source images, with history stored on your own machine and no database to run.
- The security page states its limits plainly: agents run without approval prompts, Mac access lets cloud agents act as you, and Command Guard catches only a few known commands.

## Cautions

- **Cloud agents run with full admin rights inside their sandbox and without approval prompts**, and with Mac access on they can read files and run commands on your Mac as you, so the self-host guide assumes one trusted user per machine.
- Command Guard, the only pre-execution guard, is on by default, catches a few catastrophic commands, and can be turned off.
- The project is ten weeks old, solo-authored, and releases a new build almost every day (v161 merged 69 pull requests alone), so the surface you evaluate will not be the surface you run next week.
- Subagents can share their thread's sandbox and change each other's files, and Teleport keeps your Mac's copy of a file changed on both sides, discarding the cloud copy to a side folder rather than merging.
- Phone access still runs through `getbb.app`, which belongs to bb and not to Cloudroom, until the move to `cloudroom.run` is done.
- The documentation disagrees with itself (7 harnesses in the README against 12 cloud-capable in the docs), and the pricing moved from per-agent quotas to credits with a new Super tier within one month.

## Pricing

The app is free and open source under Apache-2.0, local threads are free, and model usage stays on your own Claude, Codex, or other provider plans with no markup (cloudroom.dev pricing page, as of 2026-12-03).
Hosted cloud compute is sold in Cloud Credits, where a typical hour of agent work uses about 100.
Free costs $0 and includes 1,000 Cloud Credits a month (about 10 hours of agent work, cut from 3,000 on 2026-11-24) with 5 concurrent agents and 7 day storage.
Pro costs $50 a month for 55,000 credits plus a 10 percent bonus (about 550 hours) with 50 concurrent agents, 20 active loops, H100 and B200 GPUs on demand, a 1:1 setup call, and 1 year storage.
Super costs $150 a month for 180,000 credits plus a 20 percent bonus (about 1,800 hours) with 150 concurrent agents, priority Cloud capacity, 2 year storage, and priority support.
Ultra costs $500 a month for 650,000 credits plus a 30 percent bonus (about 6,500 hours) with 500 concurrent agents, the highest Cloud priority, 5 year storage, and a Slack channel with the founder.
A Business tier (Talk to Founder) sits above the self-serve plans with no published price.
Yearly billing takes 17 percent off, is paid once for 12 months, and is not refunded for unused months.
Self-hosting the core has no fee.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-15 | Free, Pro, Ultra | per-agent quotas read by a third-party review: Free 100 cloud agents and 25 hours every 30 days, Pro $50 a month with 1,000 agents and 300-plus hours, Ultra $500 a month with 10,000 agents and 3,000-plus hours | https://wkndagency.com/blog/cloudroom-review/ <!-- preflight-allow: https://wkndagency.com/blog/cloudroom-review/ --> |
| 2026-11-24 | Free, Pro, Super, Ultra | baseline: Cloud Credits replace the agent quotas and the Super tier is added, Free 3,000 credits a month, Pro $50 a month for 50,000, Super $150 a month for 150,000, Ultra $500 a month for 500,000 | https://www.cloudroom.dev/pricing |
| 2026-12-03 | Free, Pro, Super, Ultra | Free 3,000 -> 1,000 credits a month; Pro 50,000 -> 55,000 plus 10 percent bonus; Super 150,000 -> 180,000 plus 20 percent; Ultra 500,000 -> 650,000 plus 30 percent; Business tier listed with no price | https://www.cloudroom.dev/pricing |

## Compared to

**[Conductor](../conductor/index.md)** is the closed-source macOS app for parallel sessions with its own paid cloud; Cloudroom is open source, runs on three desktop operating systems and any harness, and gives its cloud a free tier.
**[Emdash](../emdash/index.md)** goes SSH-first to run agents next to remote code on machines you reach; Cloudroom sells and open-sources the sandbox itself and adds the live local-to-cloud handoff.
**[Paseo](../paseo/index.md)** is the self-hosted daemon driving agents from desktop, web, and mobile clients; Cloudroom's nearest open-source peer on reach, but Paseo has no hosted cloud and no teleporting session.
Choose Cloudroom for one sandbox per agent with a live handoff between laptop and cloud, Conductor for a polished Mac-only review flow, and Paseo for a relay to machines you already own.

## Bottom line

Recommended for developers who already pay for two or more coding-agent subscriptions and want agents to keep working on their own branch with the laptop closed, and who will keep Mac access off and keys scoped.
Not for teams that need approval prompts on cloud agents, several users on one self-hosted machine, or independent performance evidence before adopting.

## Changes

- 2026-11-24 - Created, landing the admission the cross-category scan routed to orchestration on 2026-11-03 on the standalone-ADE line.
- 2026-11-25 - Volatile refresh: recorded gui-v166 and core-v0.1.123 (2026-11-24, side chats picking their own agent and model) and gui-v167 and core-v0.1.124 (2026-11-25, subagents nesting six levels deep) on the two-line train, the push date refreshed to 2026-11-25.
- 2026-11-27 - Volatile refresh: recorded gui-v168 (2026-11-25), gui-v169 and gui-v170 (2026-11-26, Full Access without shell-command prompts, Computer Use in cloud threads), gui-v171 (2026-11-27, the Director plugin), and core-v0.1.126 through core-v0.1.128 on the two-line train.
- 2026-11-29 - Volatile refresh: recorded the gui/core train running to gui-v176 and core-v0.1.133 (both 2026-11-29).
- 2026-12-01 - Volatile refresh: recorded gui-v177 and gui-v178 (both 2026-11-30) and gui-v179 (2026-12-01) with core-v0.1.134 through core-v0.1.136 (2026-11-30 to 2026-12-01) on the gui/core train.
- 2026-12-03 - Volatile refresh: recorded gui-v180 (2026-12-01) and gui-v181 through gui-v183 (all 2026-12-02) with core-v0.1.137 through core-v0.1.140 on the gui/core train.
- 2026-12-03 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`), the cloudroom-core path resolving to the cloudroom repository); the pricing page re-cut its tiers since 2026-11-24, Free 3,000 to 1,000 credits a month, Pro 50,000 to 55,000 plus a 10 percent bonus, Super 150,000 to 180,000 plus 20 percent, Ultra 500,000 to 650,000 plus 30 percent, and a Business tier (Talk to Founder) listed, recorded in Pricing, Price history, and the matrix price cell.
- 2026-12-05 - Volatile refresh: recorded gui-v184 (2026-12-03) and gui-v185 through gui-v187 (all 2026-12-04) with core-v0.1.141 through core-v0.1.144 on the gui/core train.
- 2026-12-05 - Rotation re-verified: every cited URL live and re-read (the api.github.com citations through `gh api`); the pricing tiers unchanged since 2026-12-03, the README's 7-harnesses-over-4-protocols count and the docs' twelve cloud-capable harnesses with Cursor and Grok local only both standing, Teleport's five harnesses, the 84 percent contribution claim, the 400,000-subscriber channel, the single 2-point Hacker News story, and the third-party review's 2026-10-15 price snapshot; the preflight's dead-URL finding on that review answered this run to curl and the text fetcher, so the citation stays; the default branch pushed 2026-12-04 with 101 open issues.
- 2026-12-05 - Preflight finding resolved: the WKND Agency review's URL is dead (not 200, and the Wayback Machine holds no snapshot), so it stays on purpose as the citation of a page read 2026-10-29, marked for the preflight on its Reference and Price history lines.
- 2026-12-05 - Preflight finding re-checked: the WKND Agency review answered 200 to two direct fetches at midday with the review's title intact, so its reference line reads intermittent rather than dead; the preflight-allow marker stays for the checks the host fails.
- 2026-12-07 - Volatile refresh: recorded the train advancing to gui-v192 (2026-12-06, the Director's short tour and thread takeover offer) and core-v0.1.149 (2026-12-06).
- 2026-12-09 - Volatile refresh: recorded the release line advancing to gui-v195 and core-v0.1.152 (both 2026-12-08).
- 2026-12-09 - Pricing re-read per the coordinator handoff: the tiers stand as cut on 2026-12-03 (Free 1,000 credits, Pro 55,000 plus 10 percent, Super 180,000 plus 20 percent, Ultra 650,000 plus 30 percent, Business listed without a price), and the matrix price cell's as-of moved to 2026-12-09.
- 2026-12-11 - Volatile refresh: recorded the gui line running to gui-v198 (2026-12-10) past gui-v195.

- 2026-12-12 - Volatile refresh: recorded the gui line at gui-v200 (2026-12-11, GPT 6.3 Astra in Cloud threads), with the head sentence brought level with it.
- 2026-12-13 - Volatile refresh: recorded the gui line at gui-v201 (2026-12-13, retryable interrupted voice recordings).
- 2026-12-14 - Recorded the gui-v202 release (2026-12-13).
- 2026-12-15 - Recorded the gui-v203 and core-v0.1.160 releases (both 2026-12-15).
- 2026-12-17 - Recorded the gui-v206 and core-v0.1.163 releases (both 2026-12-17).
- 2026-12-20 - Volatile refresh: recorded the gui-v213 and core-v0.1.170 releases (both 2026-12-20).
- 2026-12-22 - Volatile refresh: recorded gui-v216 and core-v0.1.173 (both 2026-12-21).
- 2026-12-23 - Volatile refresh: recorded the gui line at gui-v217 and the core line at core-v0.1.174 (both 2026-12-22).
- 2026-12-25 - Volatile refresh: recorded gui-v221 (2026-12-25) with core at core-v0.1.178 (2026-12-25) as the train heads with the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-26 - Volatile refresh: recorded gui-v222 (2026-12-25) as the gui head with core still at core-v0.1.178 (GitHub API).
- 2026-12-28 - Volatile refresh: recorded gui-v225 (2026-12-27) as the gui head with core at core-v0.1.182 (GitHub releases feed).

- 2026-12-29 - Volatile refresh: recorded the gui and core trains moving to gui-v226 and core-v0.1.183 (both 2026-12-28).
- 2026-12-31 - Recorded the gui head at gui-v229 and the core line at core-v0.1.186 (both 2026-12-30) (GitHub releases feed).

## See also

- [Conductor](../conductor/index.md) - the closed Mac app Cloudroom's own comparison table names first, with cloud agents on a paid plan
- [Emdash](../emdash/index.md) - the cross-platform ADE that reaches remote code over SSH instead of selling sandboxes
- [Paseo](../paseo/index.md) - the self-hosted daemon with desktop, web, and mobile clients and no vendor cloud
- [OpenHarness](../openharness/index.md) - the command center linking machines you own over an encrypted relay, where Cloudroom hosts the machines
- [Agent Zero](../agent-zero/index.md) - the general-purpose agent whose `a0` bridge Cloudroom's adapters can run in a cloud thread
- [bb](../../surfaces/bb/index.md) - the agentic IDE whose code the Cloudroom desktop app is built on

## References

- https://api.github.com/repos/davidondrej/cloudroom - repository metadata: created 2026-09-17, pushed 2026-11-24, 1,841 stars, 318 forks, 82 open issues, Apache-2.0, as of 2026-11-24.
- https://raw.githubusercontent.com/davidondrej/cloudroom/main/README.md - the harness-plus-core split, the 7-harnesses-over-4-protocols count, Teleport, the three desktop platforms, self-hosting, and the security section.
- https://raw.githubusercontent.com/davidondrej/cloudroom/main/core/docs/setup.md - the self-host guide: one trusted user per fresh Ubuntu 24.04 VM, agents without approval prompts, a loopback HTTP API behind Tailscale or an HTTPS proxy.
- https://raw.githubusercontent.com/davidondrej/cloudroom/main/core/docs/harnesses.md - the harness adapters: Codex and Pi on native protocols, Claude Code over stream JSON, the shared ACP adapter, and the Agent Zero bridge.
- https://raw.githubusercontent.com/davidondrej/cloudroom/main/LICENSE - the Apache-2.0 license; the NOTICE file carries bb's MIT notice.
- https://api.github.com/repos/davidondrej/cloudroom/releases?per_page=10 - the two-line release train, gui-v167 and core-v0.1.124 (2026-11-25) back to gui-v164 and core-v0.1.121 (2026-11-23); re-fetched 2026-11-25.
- https://api.github.com/repos/davidondrej/cloudroom/contributors?per_page=10 - the solo-author split (davidondrej 210 commits against 3 for the next contributor).
- https://api.github.com/repos/davidondrej/cloudroom-core - the earlier repository path, which resolves to davidondrej/cloudroom.
- https://www.cloudroom.dev/ - the home page: the vendor-measured 84 percent contribution claim, the live agent counters, and the comparison table against Conductor, OpenHands, Warp, Codex, and Claude Code dated 2026-10-26.
- https://www.cloudroom.dev/pricing - the Free, Pro, Super, and Ultra plans with Cloud Credits and the yearly terms, as of 2026-12-09 (re-read unchanged since 2026-12-03).
- https://www.cloudroom.dev/security - the limits page: agents without approval prompts, full admin inside the sandbox, Mac access, Command Guard's scope, and the domains the project owns.
- https://www.cloudroom.dev/docs/teleport - what Teleport moves (five harnesses, parent threads), what stays behind, and the both-sides-changed rule.
- https://www.cloudroom.dev/docs/harnesses - the twelve cloud-capable harnesses, the local-only Cursor and Grok, and the Teleport subset.
- https://www.cloudroom.dev/docs/faq - the credit pricing restated, self-hosting without a database, and the Cloud-only features (GPUs, Cloud loops, computer use).
- https://www.cloudroom.dev/about - the team paragraph (David Ondrej, DeepAPI, Immortal Agents, the 400,000-subscriber channel) and the vendor's first-free-cloud-agents claim.
- https://www.cloudroom.dev/changelog - the per-version notes, v165 (2026-11-24) back to v160 (2026-11-19), with the pull request counts.
- https://hn.algolia.com/api/v1/search?query=Cloudroom&hitsPerPage=30 - the single Hacker News story (2 points, 1 comment, 2026-10-17) and its comment linking the launch video and the cloudroom-core path.
- https://wkndagency.com/blog/cloudroom-review/ - the 2026-10-29 third-party review: the founder's launch claim, the 2026-10-15 pricing snapshot, the security-page reading, and the finding of no outside test; intermittent as of 2026-12-05 (dead to the morning preflight and to the midday scripted checks, 200 on direct fetches the same day), kept on purpose as the citation of a page read on 2026-10-29. <!-- preflight-allow: https://wkndagency.com/blog/cloudroom-review/ -->
