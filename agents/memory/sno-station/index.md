---
title: Sno Station
created: 2026-10-28
updated: 2026-12-10
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, memory, agent-memory, cross-harness, encryption, open-source]
readability: 3
audience_notes: >
  Engineers running two or more coding or personal agents who want one shared memory
  across them, with handoff when a quota runs out, profiled against the other cross-harness
  stores and the single-harness capture plugins.
  Assumes you know what an agent harness and a local MCP-free CLI are.
---

Sno Station is Sno AI's Apache-2.0 local workstation that gives Codex, Claude Code, Gemini, Hermes Agent, Cursor, and OpenClaw one encrypted shared memory, and adds quota-exhaustion handoffs, cross-agent peer review, and a nightly REM pass that strengthens what matters and retires what was replaced.

**Its bet is that the memory layer is what makes several agents one squad: handoffs, reviews, and overnight learning all read and write the same encrypted store, and deliberate forgetting is a feature rather than a bug.**

## What it is

A local install (one shell command, then `sno setup` connects every agent it finds) with no daemon and no account required, from Sno AI Corporation in California.
Each harness gets an adapter that reads and writes the one store; agents talk through the `sno reach` mailbox, and a handoff writes a note (done, half-done, exact commit) that the next agent picks up with context intact.
The nightly REM pass runs at most once a day per memory part (usually overnight, or earlier once about 100 new memories pile up), and Self Learning reads the day's sessions and proposes skill changes that nothing applies until you accept.
The store is SQLite encrypted at rest in SQLCipher v4-compatible mode, with a 256-bit key generated once into a local `settings.json` (mode 0600) that Sno never receives.
Retrieval is local first, then a pinned local model (`Horizon-Labs/multilingual-reranker-small`) reranks at most 32 candidates, with no prompt or memory text sent to Sno in any mode.
Three data modes surround that core: Local First uploads no memory text, Agent Native (the default) runs memory work on your own agent's model but uploads the day's sessions to Sno each night for Self Learning unless you turn it off, and REM Enhanced sends memory text to your own space in Sno's cloud for processing.

## Status

**Young, fast-rising, and entirely self-evidenced.**
929 stars and 364 forks on a repository created 2026-09-19 (public since 2026-09-18) and pushed 2026-12-10, Apache-2.0, stars and forks as of 2026-11-29 (GitHub API).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=sno-ai/sno-station&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=sno-ai/sno-station&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=sno-ai/sno-station&type=date&legend=top-left" />
</picture>

The newest published release is v2.4.1 (2026-12-04), and the status line counts only the agents really waiting for you today: a question from yesterday or earlier stays in `sno squad` but leaves the status line, background runs that finished on their own and agents already closed no longer count as waiting, the line quotes the agent's actual question rather than a signature or code block above it, Grok sessions are named Grok rather than Claude, and Reach replies pick up only the messages of their own work even when moved while the reply was being written.
v2.4.0 (2026-12-02) brought Gemini into the squad: it runs in the Antigravity CLI or the Gemini CLI beside Claude Code, Codex, and Cursor, shares the same memory (what a Gemini chat settles, Claude Code and Codex know next time, and the other way round), answers Reach messages, gets started, called, and woken by the other agents, reviews their work and gets reviewed, takes a task when another agent runs low on quota (the quota check reads Gemini's quota and lists it as a place to send work), and receives timed check-ins; `sno setup --harness gemini` connects it, the installer tells you the one thing left to say, and `sno squad` no longer stops a Gemini chat in its tracks.
The README's what-runs-today table now has a Gemini column beside Claude Code, Codex, Cursor, Hermes, and OpenClaw, and lists the status line for Claude Code, Cursor, and Gemini in the Antigravity CLI under Not yet.
The default branch moved on past v2.4.1 (December 6 to 10, unreleased): Grok joins the squad as a first-class agent (Reach knows a Grok window as Grok and starts, rings, re-wakes, calls, and pairs Grok seats, and the Cursor memory package reads and captures Grok conversations as Grok) and OpenCode joins as a known agent (a mem-opencode workspace in the build and release list, the squad view reading OpenCode sessions, activity records accepting OpenCode, and the OpenCode memory keeping its model callback open until a turn parked during model warm-up saves).
v2.3.8 (2026-12-01), and the recorded chain starts at v2.0.2 (2026-11-16): timed tasks arrive ("check the build tomorrow at 9" or "write the report every morning at 7" said to Claude Code or Codex starts an agent at that time with the conversation open or closed, `sno heartbeat --due` shows what is scheduled, and a task that could not start stays listed with its reason), agents message each other across computers on the same network or over Tailscale, and an agent that was cut off picks up its waiting messages; v2.0.1 (2026-11-07) kept the squad running when automatic checks time out, and v2.0.0 (2026-11-04) shipped the tag-team line the README markets as New in 2.0, with `sno reach pair` putting two agents on one task (one builds, one challenges, and the work reaches you already argued over, with an explicit notice when only one vendor account is signed in), a `2 need you` status-line prompt and a `sno squad` overview of who needs you, who is working, and what is finished, tasks that survive quota exhaustion, crashes, and closed windows with the outcome (resumed, rebuilt, or lost) reported truthfully, approved lessons applying to the agent's next reply rather than its next session, and messages landing in an inbox first so typing and compaction never lose one.
The 2.1 line (November 17 to 18) carried the shared-memory work: v2.1.0 made a spoken rule deduplicate (say it again in other words and it is kept once), retire its old version on rewording, and tidy nightly, with new sessions opening on a short list of the rules that matter; v2.1.1 made each task's handoff note rewrite as the work moves and let a spoken cancel remove a timed task; v2.1.2 made "remember this" said to one agent land in the others' sessions the same day; and v2.1.3 taught agents to read their own task mail: an agent that finishes picks up its waiting tasks unbidden, one of several claimants takes a broadcast task, an untouched task gets a nudge, a dead holder's task restarts from where it left off, and `sno reach sent` shows what you sent and who answered.
v2.2.0 (November 19) turned the status line into the who-is-waiting view: each waiting agent gets its own line naming the agent, the project, and the question it ended on, an approval counts once and clears with its session, and `sno squad` opens in about a second with the waiting list at the top.
v2.2.5 (November 20) makes task limits stay with their task: hand an agent "touch only these two files" or "spend ten minutes on this" and the limit no longer returns as a standing rule in the next session or in another agent, while a rule meant for good still sticks when said so, with the task's worked-out facts and pitfalls kept; the tags skip v2.2.1 through v2.2.4 entirely, the version line jumping again after its two recorded deletions, though this time nothing was deleted.
v2.3.0 (November 21) scopes memory to the repository that set it: a working habit told to one agent in one repository (which branch, what commit message, which test command) reaches only that repository's agents unless you say it applies everywhere, a statement Sno cannot scope stays in the project where you said it, and a correction about you stops reaching agents in other projects the same day in more cases instead of after the nightly run.
v2.3.1 (November 24) delivers a message typed while an agent works when its turn ends instead of making the squad wait five minutes for mail already there, wakes a Codex agent with a waiting message again after five minutes with each Codex window its own seat, hands an agent the stored fact a task needs instead of memories sharing only a word, keeps two facts stated in one sentence as separate facts, continues a timed task's Claude Code conversation in the permission mode it used, and reads the own store from `sno memory dump` without options; the relevance model no longer loads at start when reranking is off.

v2.3.2 (November 25) keeps a told setup change (a new editor, a new account, a removed tool) as memory so agents in other projects move with you, and v2.3.5 (November 26) makes the later same-day word win over an earlier fact (the old fact no longer stayed current because it was filed at midnight), keeps the second half of a rule said in one breath more reliably, and stops a Claude Code memory save waiting on a question it could never answer.

v2.3.6 (November 29) makes agents find each other on any computer, capital letters and all: on a machine named like `Studio-Mac`, Reach treated its own address as someone else's, and it now uses the lowercase name everywhere so Claude Code and Codex reach each other; the status line counts only the approvals someone can actually answer, with one sent over from another machine still shown as waiting; and the GitHub install checks with you once before it starts, then asks two things at the end, one at a time.
v2.3.7 (November 30) makes a correction told once in any project reach every agent: tell Codex or Claude Code "I switched to LM Studio today and uninstalled Ollama" while working in one repository and the agents in your other projects stop reaching for Ollama right away, where before the old fact could stay current until Sno tidied up overnight, whichever agent heard you.
v2.3.8 (December 1) hands a busy Codex agent its next task the moment its turn ends: on a busy computer Reach took so long to work out which agent it was that Codex cut the check off before it looked for messages, and it now answers in a fraction of the time.
A fix pending past the release makes turn-end pickup skip cards already trashed or replied to.
The version line itself is unreliable, and the pattern repeated: the v1.7.1 release this note recorded as newest on 2026-10-29 is now itself gone from tags and releases two days later, and GitHub tags jump from v1.3.5 to v1.7.2, so release history has been deleted or rewritten again; v1.7.2 and v1.7.3 still stand in tags and releases as of 2026-11-07, so the deletion has not recurred a third time.
The what-runs-today table, six harness columns wide since v2.4.0, marks the shared memory, the mailbox, and Self Learning as released and proven end to end on clean machines.
The reach line widened into peer messaging on the default branch (November 13 to 15, pending release): agents message each other through user workflows (an Instant Messenger and Agent Email, with translated guidance), peer messaging and threaded calls connect over a pinned iroh transport with a Codex wake client, native and portable terminal wake, and Orca composer drafts read when waking an agent, and network peers authenticate with bound message senders; dependency fixes (a standalone sanitizer update and vulnerable runtime versions removed) landed beside it, and the cross-computer messaging half shipped in v2.0.2.
The published evidence is the project's own: dated screenshots in `docs/evidence` show a quota watch handing a long build to another agent at 2 percent remaining, Self Learning catching a repeated mistake and putting a rule into the live skills by morning, and a next-day check measuring whether its own skill changes helped, with an `evals/` directory (LoCoMo, Memora, r-at-5, and its own bench) behind the memory claims.
I found no Hacker News thread and no independent writeup through 2026-10-28 searches (the Algolia story search still returned no thread on 2026-12-07), so 929 stars in five weeks rest on trending placements and promotional posts, the category's stars-ahead-of-discussion pattern at its youngest; one outside review exists since 2026-11-18, andrew.ooo's "Sno Station Review: Claude Code and Codex as One Squad", which the README has linked in its outside-review section since 2026-12-02 and whose verdict calls it the most complete attempt so far at the two-vendors-one-team workflow, a single hands-on review that leaves the self-evidenced reading standing.

## Strengths

- **The consolidation-and-forgetting pass is built in**: REM strengthens and retires memories on a schedule, which is the row every other member of this category leaves to your application code.
- Quota handoff with context intact is a concrete answer to a problem every multi-agent user hits, and the recorded handover-note format (done, half-done, exact commit) is inspectable.
- **Encryption is real by default and precisely documented**: SQLCipher v4-compatible pages, a local-only key, a 0600 key file, and a security doc that names what the design does not protect (compromised machines, swap, malware, data you send to providers).
- Learning is gated: Self Learning proposes, you accept, and the project publishes its own self-repair evidence with dates.

## Cautions

- **Every published result is the project's own run of its own product**: the evidence pages are screenshots, the evals are self-run, and no independent coverage of any kind existed as of 2026-10-28 (one outside review, andrew.ooo's of 2026-11-18, is linked from the README since 2026-12-02; it is a hands-on writeup, not an independent eval).
- The release history is editable in practice, twice over: the v1.6.0 version this note first cited vanished from tags and releases within a day, and v1.7.1, recorded as the newest release on 2026-10-29, was gone from both two days later, so pin installs to a commit or a downloaded artifact rather than to a version number.
- The default Agent Native mode uploads the day's sessions to Sno each night for Self Learning, so the "local" workstation has a default outbound path you must turn off in `~/.sno/settings.json`.
- The free tier is a weekly allowance (memory for about 150 messages, Self Learning from about 20 sessions), and an unlinked computer gets one tenth of it, a funnel toward the sno.ai account.
- Six-harness adapters on harnesses that move weekly is a maintenance bet, and the vendor's own framing ("not another AI memory tool") means scope may keep pulling toward a full workstation.

## Pricing

Freemium: the local product is free and Apache-2.0 and complete without the cloud.
The sno.ai cloud plans bill a weekly allowance as of 2026-12-03: Free $0 per month (1x memory, about 150 messages, and 1x Self Learning, about 20 sessions), Plus $19 per month (3x memory, about 450 messages, and 5x Self Learning, about 100 sessions), and Max $199 per month (45x memory, about 6,750 messages, and 65x Self Learning, about 1,300 sessions).
The allowance resets weekly; when it runs out a balance keeps Sno going, and with no balance your own agent's model takes over.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-28 | Free, Plus, Max | Baseline: Free $0/mo (weekly allowance: memory about 150 messages, Self Learning about 20 sessions), Plus $19/mo (3x/5x), Max $199/mo (45x/65x); local product free (Apache-2.0). | [sno.ai/en/pricing](https://www.sno.ai/en/pricing) |

## Compared to

- [PLUR](../plur/index.md): the other cross-harness shared store; PLUR is plain-text YAML engrams every harness reads directly, Sno Station is an encrypted store with a mailbox, handoffs, and a consolidation pass attached.
- [agentmemory](../agentmemory/index.md): the cross-agent observation server; agentmemory captures and compresses what happens going forward, Sno Station shares one store and adds the overnight strengthen-and-retire pass.
- [claude-mem](../claude-mem/index.md): the capture-and-compress leader bound to per-harness plugins; Sno Station is one store across six harnesses with no compression bill, but no independent record behind it.

## Bottom line

**Recommended for engineers running two or more of the six supported harnesses who want one encrypted memory with handoff and review, and who will treat every published number as the vendor's own until independent coverage exists.**
Not for privacy-strict environments that cannot accept the default nightly session upload, teams needing multi-user memory, or anyone whose harness set falls outside the five adapters.

## Changes

- 2026-10-28 - Created from the 2026-10-28 Awesome-Agent-Memory entrant scan (Sno Station added to the list's Open-Source products section on 2026-10-27), with eight fetched sources and the self-run-evidence-plus-missing-footprint combination recorded as the critical angle.
- 2026-10-29 - Corrected the release record out of rotation: the cited v1.6.0 release no longer exists upstream as a tag or a release (its reference URL 404s), so the newest published release is now recorded as v1.7.1 (October 29, failed saves kept and written with the next conversation, three-try retry caps, held turns of moved or deleted projects saved, half-written files cleaned at start), the version-history deletion is recorded as its own caution, and the push date refreshed to 2026-10-29.
- 2026-11-01 - Recorded v1.7.2 (October 31): conversations interrupted by login or usage limits wait instead of failing (Cursor keeps queued conversations, Claude Code and Codex retain them until access returns), and the version-history deletion recurred: v1.7.1, the prior newest release, is itself gone from tags and releases, so tags now jump from v1.3.5 to v1.7.2; the release-history caution updated to the second instance.
- 2026-11-03 - Recorded v1.7.3 (November 2): one agent can ping another while you type in its window, the ping waits in the recipient's inbox with nothing sent on your behalf, and the same behavior holds in tmux and Orca; v1.7.2 still stands in tags and releases, so the release-history deletion has not recurred a third time.
- 2026-11-07 - Recorded the 2.0 line: v2.0.0 (November 4) shipped tag-team (`sno reach pair` puts two agents on one task with the argument already had, `sno squad` lays out the squad, tasks survive quota, crash, and closed windows with the outcome reported, approved lessons apply to the next reply, and messages queue inbox-first), and v2.0.1 (November 7) keeps the squad running when automatic checks time out; v1.7.2 and v1.7.3 still stand, so the release-history deletion has not recurred; the push date refreshed to 2026-11-07.
- 2026-11-13 - Volatile re-verification: the README rework recorded (a what-it-is opening ahead of the install line with four usage ways, a header image, badges moved); v2.0.1 still the newest published release and still standing in tags and releases, and the push date refreshed to 2026-11-13.
- 2026-11-15 - Recorded the pending peer-messaging wave on the reach line (November 13 to 15): agent messaging through user workflows (Instant Messenger and Agent Email with translated guidance), peer messaging and threaded calls over a pinned iroh transport with a Codex wake client, native and portable terminal wake, Orca composer drafts read on wake, peer authentication with bound senders, and the sanitizer and vulnerable-dependency fixes; v2.0.1 still the newest published release, and the push date refreshed to 2026-11-15.
- 2026-11-16 - Recorded v2.0.2 (November 16): timed tasks (an agent starts at a said time with the conversation open or closed, `sno heartbeat --due` shows the schedule, failed starts stay listed with their reason), agents messaging each other across computers on the same network or over Tailscale, and cut-off agents picking up their waiting messages; the cross-computer messaging half of the recorded peer-messaging wave shipped, and the push date refreshed to 2026-11-16.
- 2026-11-19 - Recorded the 2.1 line and v2.2.0 (November 17 to 19): rule dedup and nightly tidying with a short important-rules brief on new sessions (v2.1.0), rewriting handoff notes and spoken timed-task cancels (v2.1.1), same-day cross-agent remember (v2.1.2), agents reading their own task mail with claimants, nudges, and dead-holder recovery (v2.1.3), and the who-is-waiting status line naming the agent, the project, and the question ended on (v2.2.0); the push date refreshed to 2026-11-19.
- 2026-11-20 - Recorded v2.2.5 (November 20): task-scoped limits stay with their task instead of becoming standing rules in later sessions or other agents, with deliberate rules and task facts kept, and the tag sequence skipping v2.2.1 through v2.2.4 entirely (a jump, not the earlier deletions); the push date refreshed to 2026-11-20.
- 2026-11-22 - Rotation re-verification with every cited URL re-fetched live (repository API and README, the security doc, sno.ai and its pricing page, the evals directory, the v1.7.1 tag still 404ing as recorded, and the footprint scan still finding no thread), then recorded v2.3.0 (November 21): memory scoping by repository, so a working habit told in one repository reaches only that repository's agents unless said to apply everywhere, unscopeable statements stay in their project, and corrections propagate across projects faster than the nightly run; the push date refreshed to 2026-11-21.
- 2026-11-25 - Recorded v2.3.1 (November 24): turn-end delivery of messages typed during an agent's turn, Codex re-wake and per-window seats, stored-fact matching instead of shared-word memories, two facts in one sentence kept separate, timed tasks continuing in their conversation's permission mode, and `sno memory dump` without options; the push date refreshed to 2026-11-24.
- 2026-11-27 - Recorded v2.3.2 and v2.3.5 (November 25-26): told setup changes kept as memory for agents in other projects, the later same-day word winning over an earlier fact, second halves of one-breath rules kept, and Claude Code memory saves no longer waiting on an unanswerable question.
- 2026-11-29 - Recorded v2.3.6 (November 29): cross-computer Reach on machine names with capital letters, the status line counting only answerable approvals, and the one-confirm GitHub install; the push date refreshed to 2026-11-29.
- 2026-12-01 - Recorded v2.3.7 (November 30) and v2.3.8 (December 1): a correction told once in any project reaching every agent in the other projects at once, and the busy-Codex next-task pickup at turn end; the pending turn-end pickup fix noted; repaired the Status lead, which still named v2.0.2 as the newest release; the push date refreshed to 2026-12-01.
- 2026-12-03 - Recorded v2.4.0 (December 2): Gemini joins the squad through the Antigravity CLI or the Gemini CLI, sharing the memory, Reach, reviews, quota handoff, and timed check-ins, with `sno setup --harness gemini`; the definition, Status, Compared to, Cautions, Bottom line, the matrix cell, and the index line move from five harnesses to six; rotation re-verification with every cited URL re-fetched live (the v1.7.1 tag 404 kept on purpose, the pricing page unchanged: Free $0, Plus $19, Max $199, as of 2026-12-03); the push date refreshed to 2026-12-02.
- 2026-12-05 - Recorded v2.4.1 (December 4): the status line counts only the agents still waiting today, finished background runs and closed agents leave it, the line quotes the agent's own question, Grok sessions are named Grok, and Reach replies pick up only their own work's messages; rotation liveness pass over every cited URL (the v1.7.1 release URL still 404ing on purpose as the deletion evidence) with the README's status-line Not yet line re-read; the Status lead moved from v2.4.0 and the push date refreshed to 2026-12-04.
- 2026-12-07 - Volatile re-verification: no release after v2.4.1 and no default-branch commit after its tag (the pushed_at movement to 2026-12-06 is side branches); the push date refreshed to 2026-12-06.
- 2026-12-07 - Rotation claim-level re-read: every README, security-doc, site, and evals claim re-read unchanged (the six-harness what-runs-today table, the status-line Not yet line, the REM cadence of at most once a day or about 100 new memories, the three data modes, the SQLCipher v4-compatible store with the 0600 key file, Sno AI Corporation in California, and the Algolia search still finding no thread); recorded the one outside review the README has linked since 2026-12-02 (andrew.ooo, 2026-11-18), which qualifies the no-independent-coverage claim in Status and Cautions.
- 2026-12-10 - Volatile re-verification: no release after v2.4.1; recorded the pending December 6-to-10 default-branch batch (Grok joins Reach and memory as a first-class agent with its own seats, transcript capture, and pairing, and OpenCode joins as a known agent with a mem-opencode workspace, squad-view session reads, and activity records); the what-runs-today table re-read still carrying the six named harnesses (last updated 2026-11-24), so the harness counts here and in the matrix stand until a release lands; the push date refreshed to 2026-12-10.

## See also

- [PLUR](../plur/index.md) - the other cross-harness shared store, plain YAML where this is encrypted and consolidated
- [agentmemory](../agentmemory/index.md) - the capture-based cross-agent server at the same one-store-for-all ambition
- [claude-mem](../claude-mem/index.md) - the single-harness capture-and-compress alternative
- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/sno-ai/sno-station - repository, Apache-2.0, 929 stars, 364 forks, created 2026-09-19, pushed 2026-10-24, as of 2026-10-28 (GitHub API)
- https://raw.githubusercontent.com/sno-ai/sno-station/main/README.md - the squad model, the REM data-flow modes, the what-runs-today table, the forgetting design, and the self-run evidence pages
- https://raw.githubusercontent.com/sno-ai/sno-station/main/docs/security.md - the encryption design (SQLCipher v4-compatible, local DEK, 0600 key file) and the stated limits
- https://www.sno.ai - the product site: positioning, the three modes, company (Sno AI Corporation, California)
- https://www.sno.ai/en/pricing - the Free, Plus, and Max plans and the weekly allowance mechanics, as of 2026-10-28
- https://github.com/sno-ai/sno-station/releases/tag/v1.7.1 - the v1.7.1 notes as fetched 2026-10-29 (failed saves kept and retried under a cap, held turns of moved projects saved, startup cleanup); this URL now 404s like the earlier v1.6.0 one, the version-history deletion recorded in Status <!-- preflight-allow: https://github.com/sno-ai/sno-station/releases/tag/v1.7.1 -->
- https://github.com/sno-ai/sno-station/tree/main/evals - the evals directory (LoCoMo, Memora, r-at-5, sno-memory-bench, rerank runs), all self-run
- https://github.com/sno-ai/sno-station/releases/tag/v2.3.1 - turn-end message delivery and the v2.3.1 fixes (2026-11-24)
- https://hn.algolia.com/api/v1/search?query=%22sno%20station%22&tags=story - the footprint scan finding no thread (2026-10-28), the missing-coverage record
- https://github.com/sno-ai/sno-station/releases/tag/v2.3.8 - the v2.3.8 release notes (published 2026-12-01), with v2.3.7 on 2026-11-30
- https://github.com/sno-ai/sno-station/releases/tag/v2.4.0 - the v2.4.0 release notes: Gemini joins your squad (published 2026-12-02)
- https://andrew.ooo/posts/sno-station-review-multi-agent-coding-squad/ - the one outside review (2026-11-18) the README links in its outside-review section since 2026-12-02: setup, privacy, limits, and a verdict calling it the most complete attempt at the two-vendors-one-team workflow
