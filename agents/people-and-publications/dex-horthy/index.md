---
title: Dex Horthy
created: 2026-09-24
updated: 2026-12-26
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, people, publications, developer, agents, context-engineering]
readability: 3
audience_notes: >
  Engineers building LLM-powered software who want production-grade principles for agent architecture, owned context windows, and human checkpoints.
  Assumes you have tried an agent framework, hit its quality ceiling around 80 percent, and are deciding what to build yourself.
---

Dex Horthy is the founder of HumanLayer and author of 12-Factor Agents, the most-starred open methodology for building reliable LLM applications.

**His sustained publication is not a blog but a methodology plus a weekly live show: 12-Factor Agents gave agent builders a shared vocabulary for owning context, and the weekly AI That Works recordings document the practice in public, while the written cadence is irregular and the product chapter ended in December 2026, with HumanLayer acquired by Factory and its hosted service shut down.**

## What it is

12-Factor Agents (github.com/humanlayer/12-factor-agents) states twelve principles, including own your prompts, own your context window, tools are just structured outputs, contact humans with tool calls, and make your agent a stateless reducer, under a CC BY-SA 4.0 content license, with 26.7k stars and 2.0k forks as of 2026-10-15.
AI That Works is his weekly Zoom show and podcast with Vaibhav Gupta (BAML), every Tuesday at 10 AM PST, 85 aired numbered episodes dated from 2025-03-31 through 2026-12-15, each with code in a public repo, with nothing beyond #85 listed as of 2026-12-26.
The Outer Loop is his Substack ("AI Agents, Human in the Loop, maybe-agi", launched about two years ago), with the archive behind the subscribe wall.
HumanLayer itself pivoted from a human-approval API into what the site called a multiplayer coding agent IDE and cloud, "the multiplayer control plane for your software factory" (a desktop app, a web app, and a daemon on each host running Claude Code, Codex, OpenCode, and Pi, plus tasks, artifacts, and an RPI-to-QRSPI workflow), with a free Starter tier for teams of up to three, Pro at $100/user/month, and BYOK for Claude Code, Codex, and Copilot, and that chapter has closed: HumanLayer announced it was joining Factory on 2026-11-04, and hosted HumanLayer shut down on 2026-12-04, with the web app, the API, and desktop sync off, paid subscriptions cancelled with refunds of 3+ months, new signups closed, and all customer data and backups deleted by the end of the year, leaving the Apache-2.0 open-source stack as the self-host path.
The open-source story moved in two steps in 2026: from June 2026 the repo's own README declared the earlier open-source code, the human-approval HITL control included, largely deprecated ("pretty much all deprecated") in favor of a closed rebuild, and on 2026-10-22 the repo itself became the rebuilt workspace's open-source monorepo (Apache-2.0, 12.8k stars as of 2026-11-05), with the earlier code preserved on the legacy branch and the legacy-final tag.
Two names run through the repository, and its page can mislead on that: the README still says HumanLayer and the site is now the shutdown notice, while the release GitHub marks latest is still titled codelayer-0.20.0 (tag pro-0.20.0, built from a 2025-12-18 commit, re-read 2026-12-26) and the daemon's source keeps a codelayer agent directory beside its claudecode one.
CodeLayer is an old inner name rather than a new pivot: PR #356, merged 2025-07-27 under the title "Change Tauri app name to CodeLayer and update icons", brought it in during July 2025, and the Tauri build's productName reads HumanLayer again as of 2026-12-26.

## Status

Active on a talk-first cadence.
AI That Works ran #85 (AI Coding for Normies) on its 2026-12-15 slot with a recording and a code link in the show repo, after #84 (Property Testing and Formal Verification for UIs, with Oskar Wickstrom, aired 2026-12-08), #83 (Agentic Backpressure at Scale, aired 2026-12-01), #82 (No Vibes Allowed: Shipping in the Opus 5.5 Era, aired 2026-11-24), #81 (Emergent Behaviors with Gabe Orlanski, creator of SlopCodeBench, aired 2026-11-17), and #80 (Using AI for Writing, aired 2026-11-10), each with a recording and a code link in the show repo, and the repo lists nothing beyond #85 as of 2026-12-26.
So 85 aired numbered episodes stand as of 2026-12-26, and the dependable publication is the weekly recorded conversation.
The 12-factor repo has been dormant since 2025-09-21: 273 commits with the newest on that date and none in the roughly fifteen months since as of 2026-12-26, and 2026 re-posts of it on HN drew 1 to 3 points, indicating maintenance-mode mindshare after the April 2025 spike (the original Show HN took 475 points and 78 comments).
The commercial product is gone: HumanLayer joined Factory (announced 2026-11-04) and hosted HumanLayer shut down on 2026-12-04, while the open-source monorepo stays active under Apache-2.0 with its newest commit on 2026-12-20 and the release marked latest still pro-0.20.0, titled codelayer-0.20.0 (re-read 2026-12-26).
His own show bio still reads: founder at HumanLayer, 10+ years building devops tools at Replicated, Sprout Social, and JPL, "coiner of the term Context Engineering".
I read the trajectory as: methodology in 2025, product in 2026, product absorbed into Factory by December 2026, with the methodology and the show as the durable publication and the open-source stack as the artifact that outlives the hosted service.

## Strengths

- Factor 3 (own your context window) and factor 7 (contact humans with tool calls) became shared vocabulary, and the guide remains the cleanest articulation of "mostly just software, with LLM steps sprinkled in".
- The framework skepticism is earned and specific: 100+ SaaS builder conversations distilled into "take small, modular concepts into your existing product" instead of greenfield framework adoption.
- He engages critics in public; the Show HN thread shows him answering framework defenders, eval skeptics, and cost arguments point by point.
- The show ships code per episode, so claims are checkable against artifacts rather than slides.

## Cautions

- The commercial route ended in an acquisition: the team joined Factory (announced 2026-11-04) and the hosted product shut down on 2026-12-04, so the stack the methodology sold no longer exists as a buyable product.
- The "coiner of the term Context Engineering" billing is contested; the term's spread is usually traced to Tobi Lutke's June 2025 tweet amplified by Karpathy (see Simon Willison's definition post), which predates only part of that story, and the 12-factor repo itself treats context engineering as factor 3's subject rather than a coinage.
- The written output is talk-driven and irregular: the Substack archive is not publicly browsable, the repo is quiet, so anyone following him for text will be disappointed.
- The guide optimizes for build-it-yourself control, which is the right bias for product teams at the reliability frontier and the wrong one for teams that just need a working harness.
- The open-source history is choppy: the repo has carried the rebuilt product under Apache-2.0 since 2026-10-22, but the original open-source HITL code that factor 7's vocabulary grew from sits deprecated on the legacy branch, so read the repo's history before reading the methodology as one continuous artifact.
The open source is not a supported self-host either: the README calls its infrastructure copy "a reference, not a supported install", and with the hosted shutdown there is no Cloud fallback to lean on.

## Pricing

The methodology and the show are free.
The hosted HumanLayer product is gone: the service shut down on 2026-12-04, billing is off for everyone, all paid subscriptions were cancelled with refunds of 3+ months of fees, and new signups are closed, leaving the Apache-2.0 open-source stack for self-hosting at your own cost.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-24 | HumanLayer Pro | Baseline: Starter free for teams of up to three; Pro $100/user/month with BYOK. | https://humanlayer.dev/ |
| 2026-12-04 | Hosted HumanLayer | Shut down alongside the Factory acquisition: billing off, paid subscriptions cancelled with 3+ month refunds, new signups closed; the open-source stack remains free to self-host. | https://humanlayer.dev/shutdown |
| 2026-12-05 | HumanLayer Starter | Session cap of 200 a month first recorded; the free-for-three terms and the $100/user/month Pro price are unchanged. | https://humanlayer.dev/ |

## Compared to

- [Hamel Husain](../hamel-husain/index.md): Husain's discipline is measurement and evals, Horthy's is architecture and control flow; read Husain when you do not know whether it works, Horthy when you must decide what to own.
- [Simon Willison](../simon-willison/index.md): Willison documents the whole landscape daily, Horthy argues one methodology weekly; breadth versus a single playbook.
- [Steve Yegge](../steve-yegge/index.md): both are opinionated builders with products; Yegge declares manifestos that his code may later falsify, Horthy codifies checklists designed to survive model churn.

## Bottom line

**Recommended for engineers designing their own agent runtime who want battle-tested principles for context ownership, state, and human checkpoints.**
Not for people who want regular written analysis, model research, or a neutral survey of alternatives, and no longer for teams shopping for a hosted product, since HumanLayer's hosted service shut down with the Factory acquisition and what remains is the methodology, the show, and the open-source stack.

## Top 5 recommended reading

- [12-Factor Agents](https://github.com/humanlayer/12-factor-agents) - The methodology itself, twelve principles from owning your context window to stateless reducers, the vocabulary agent builders now share.
- [12-Factor Agents: Patterns of reliable LLM applications (AI Engineer talk)](https://www.youtube.com/watch?v=8kMaTybvDUw) - His 17-minute AI Engineer World's Fair talk, the fastest way to hear the argument in his own voice.
- [12-factor Agents: Patterns of reliable LLM applications (Show HN thread)](https://news.ycombinator.com/item?id=43699271) - The launch thread where he answered framework defenders, eval skeptics, and cost arguments point by point.
- [AI That Works](https://github.com/ai-that-works/ai-that-works) - The weekly show he runs with Vaibhav Gupta, 85 aired numbered episodes with working code for every claim.
- [A Brief History of Ralph](https://humanlayer.dev/blog/brief-history-of-ralph) - His first-person account of the viral Ralph Wiggum loop technique, his best durable blog post.

## Changes

- 2026-09-24 - Created.
- 2026-09-24 - Added the Top 5 recommended reading section.
- 2026-10-07 - Episode #77 (Building a Memory Pipeline) confirmed aired on schedule on 2026-10-06 per the show repo's episode list, replacing the "scheduled" wording in Status.
- 2026-10-15 - Episode #78 (the Software Factory Debate with Warp's CTO) confirmed aired on schedule on 2026-10-13 with #79 scheduled for 2026-10-20, and the 12-Factor Agents count moved to 26.7k stars; show repo and GitHub API fetched this run.
- 2026-10-29 - Rotation re-verification, every cited URL re-fetched and live: #78 confirmed aired 2026-10-20 (the show repo moved it off the 10-13 listing the last check recorded), #79 aired 2026-10-27, and #80 is scheduled for 2026-11-03, so the aired-episode count moved to 79; added the Pricing and Price history sections the note format mandates (the $100/user/month Pro price is unchanged).
- 2026-11-05 - Out-of-rotation accuracy check on the humanlayer open-source HITL handoff, with every cited URL re-fetched this run: confirmed the repo's own README carried from June 2026 until the pivot ("pretty much all deprecated ... try the rebuild") and the 2026-10-22 pivot commit that open-sourced the rebuilt workspace monorepo (Apache-2.0, 12.8k stars as of 2026-11-05) while moving the earlier open-source code, the HITL approval control included, to the legacy branch and the legacy-final tag; What it is, Cautions, and References updated, and Status notes #80 still flagged upcoming in the show repo after its 2026-11-03 slot.
- 2026-11-22 - Rotation re-verification, every cited URL re-fetched and live: #80 (Using AI for Writing) aired 2026-11-10 per the show repo's episode list, which moved it off its 2026-11-03 slot, so the aired count moves to 80, #79 now lists as "SlopCodeBench: The New Metrics", #81 is upcoming 2026-11-17, and the HumanLayer pricing re-read unchanged (Starter free for teams of up to three, Pro $100/user/month).
- 2026-12-05 - Out-of-rotation re-verification on the CodeLayer sighting, every cited URL re-fetched and live: the repo README and the site still say HumanLayer while GitHub releases are titled CodeLayer (the release marked latest, pro-0.20.0, is codelayer-0.20.0, built from a 2025-12-18 commit) and the daemon keeps a codelayer agent directory, so the 2026-10-22 pivot claim stands and What it is now explains the two names; the site's "multiplayer coding agent IDE and cloud" wording, the README's "a reference, not a supported install" self-hosting line, and Starter's 200-sessions-a-month cap (recorded in Pricing and Price history) added; #81 (2026-11-17) and #82 (2026-11-24) aired with #83 listed for 2026-12-01, so the aired count moves to 82; the 12-factor repo's newest commit read as 2025-09-21, so Status calls it dormant instead of slow, and the HN re-post range is corrected to 1 to 3 points.
- 2026-12-14 - Rotation re-verification, every cited URL re-fetched and live: #83 (Agentic Backpressure at Scale) aired 2026-12-01 per the show repo's episode list, which still lists #84 (Property Testing and Formal Verification for UIs, with Oskar Wickstrom) as upcoming on its 2026-12-08 slot, so the aired count moves to 83; the product repo's last push re-read as 2026-12-06 and the HumanLayer pricing re-read unchanged (Starter free for teams of up to three with 200 sessions a month, Pro $100/user/month); the 12-factor repo's newest commit re-read as 2025-09-21 through the GitHub API, so the dormancy claim stands.
- 2026-12-17 - Rotation re-verification, every cited URL re-fetched and live: #84 aired 2026-12-08 per the show repo's episode list, so the aired count moves to 84, while #85 (AI Coding for Normies) still lists only a register link two days past its 2026-12-15 slot; the 12-factor repo's newest commit re-read as 2025-09-21, the product repo's last push re-read as 2026-12-06 with the release marked latest still codelayer-0.20.0, the 2026 HN re-post range re-read as 1 to 3 points, and the HumanLayer pricing re-read unchanged (Starter free for teams of up to three with 200 sessions a month, Pro $100/user/month).
- 2026-12-26 - Rotation re-verification, every cited URL re-fetched and live: HumanLayer joined Factory (announced 2026-11-04) and hosted HumanLayer shut down on 2026-12-04, with billing off, paid subscriptions cancelled with 3+ month refunds, new signups closed, and customer data deleted by end of year, so the thesis, What it is, Cautions, Pricing, and Price history were rewritten around the acquisition and shutdown; #85 (AI Coding for Normies) confirmed aired 2026-12-15 with nothing beyond it listed, so the aired count moves to 85; the 12-factor repo's newest commit re-read as 2025-09-21, the monorepo's newest commit re-read as 2026-12-20, the release marked latest re-read as still pro-0.20.0, the Tauri names re-read as HumanLayer, and the HN re-post range re-read as 1 to 3 points.

## See also

- [Hamel Husain](../hamel-husain/index.md) - the measurement-side counterpart to his architecture-side principles
- [Simon Willison](../simon-willison/index.md) - the daily landscape feed against his single-methodology depth
- [Context management patterns](../../context-management-patterns/index.md) - the pattern stream factor 3 anticipated and feeds
- [Steve Yegge](../steve-yegge/index.md) - the other builder-voice, one that declares manifestos where Horthy ships checklists

## References

- https://github.com/humanlayer/12-factor-agents - the guide: all twelve factors, licenses, 26.7k stars and 2.0k forks as of 2026-10-15, related resources and talks
- https://humanlayer.dev/ - now the shutdown notice: the Factory acquisition, the hosted shutdown and its terms, and the Apache-2.0 self-host pointer (the product site it replaced carried the tier pricing recorded in Price history)
- https://humanlayer.dev/blog/humanlayer-joins-factory - the 2026-11-04 acquisition announcement by Dex & Kyle
- https://humanlayer.dev/shutdown - the shutdown page: hosted shutdown effective 2026-12-04, billing off with 3+ month refunds, data deletion by end of year, and the self-host path
- https://factory.com/news/humanlayer - Factory's own announcement of the acquisition
- https://hn.algolia.com/api/v1/search?query=%22humanlayer%22%20factory&tags=story - the acquisition's HN footprint ("Factory Acquires HumanLayer", 6 points, 2026-11-04)
- https://github.com/ai-that-works/ai-that-works - the weekly show: episode list #1 through #85 with dates, hosts' bios, per-episode code, and a toolkit table that lists CodeLayer as an agentic coding tool
- https://news.ycombinator.com/item?id=43699271 - the April 2025 Show HN (475 points, 78 comments) with his in-thread responses to critics
- https://theouterloop.substack.com/about - his Substack exists, its topic line, and its roughly two-year launch age
- https://simonwillison.net/tags/context-engineering/ - the community record of how the term spread (Lutke tweet, Karpathy amplification), used to weigh the coiner claim
- https://hn.algolia.com/api/v1/search?query=%2212-factor+agents%22&tags=story - 2026 re-posts of the guide drawing minimal traction, evidence on current mindshare (re-read 2026-12-26)
- https://raw.githubusercontent.com/humanlayer/humanlayer/99abe673498cf8bdcd5f989aebe9406a27185b3b/README.md - the June 2026 to October 2026 repo README declaring the open-source code "pretty much all deprecated" in favor of the rebuild
- https://github.com/humanlayer/humanlayer/commit/d8197bab07 - the 2026-10-22 pivot commit: the rebuilt workspace replaces the earlier open-source code, which stays on the legacy branch and the legacy-final tag
- https://github.com/humanlayer/humanlayer - the rebuilt open-source monorepo (Apache-2.0, 12.8k stars and 1.1k forks as of 2026-11-05) and its current workspace README, whose self-hosting section calls the infrastructure copy "a reference, not a supported install"
- https://github.com/humanlayer/humanlayer/releases - the release list: the release marked latest is tagged pro-0.20.0 and titled codelayer-0.20.0 (re-read 2026-12-26), and the 2026-02 nightly builds carry the codelayer-0.1.0 prefix
- https://github.com/humanlayer/humanlayer/tree/main/apps/riptide-daemon/src/agents - the daemon's agent directories (claudecode, codelayer, shared)
- https://github.com/humanlayer/humanlayer/commit/ee6c5763ef - the earliest commit whose message names CodeLayer (July 2025), inside PR #356
- https://github.com/humanlayer/humanlayer/commit/c61b96c4d6 - the 2025-07-27 merge commit of PR #356, "Change Tauri app name to CodeLayer and update icons"
- https://github.com/humanlayer/humanlayer/blob/main/apps/riptide-native/tauri.conf.json - the Tauri build's current productName and window title, both HumanLayer (read 2026-12-26)
