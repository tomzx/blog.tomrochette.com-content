---
title: Sno Station
created: 2026-10-28
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, memory, agent-memory, cross-harness, encryption, open-source]
readability: 3
audience_notes: >
  Engineers running two or more coding or personal agents who want one shared memory
  across them, with handoff when a quota runs out, profiled against the other cross-harness
  stores and the single-harness capture plugins.
  Assumes you know what an agent harness and a local MCP-free CLI are.
---

Sno Station is Sno AI's Apache-2.0 local workstation that gives Codex, Claude Code, Gemini, Hermes Agent, Cursor, OpenClaw, Grok, and OpenCode one encrypted shared memory, and adds quota-exhaustion handoffs, cross-agent peer review, and a nightly REM pass that strengthens what matters and retires what was replaced.

**Its bet is that the memory layer is what makes several agents one squad: handoffs, reviews, and overnight learning all read and write the same encrypted store, and deliberate forgetting is a feature rather than a bug.**

## What it is

A local install (one shell command, then `sno setup` connects every agent it finds) with no daemon and no account required, from Sno AI Corporation in California.
Each harness gets an adapter that reads and writes the one store; agents talk through the `sno reach` mailbox, and a handoff writes a note (done, half-done, exact commit) that the next agent picks up with context intact.
The nightly REM pass runs at most once a day per memory part (usually overnight, or earlier once about 100 new memories pile up), and Self Learning reads the day's sessions and proposes skill changes that nothing applies until you accept.
The store is SQLite encrypted at rest in SQLCipher v4-compatible mode, with a 256-bit key generated once into a local `settings.json` (mode 0600) that Sno never receives.
Retrieval is local first, then a pinned local model (`Horizon-Labs/multilingual-reranker-small`) reranks at most 32 candidates, with no prompt or memory text sent to Sno in any mode.
Three data modes surround that core: Local First uploads no memory text, Agent Native (the default) runs memory work on your own agent's model but uploads the day's sessions to Sno each night for Self Learning unless you turn it off, and REM Enhanced sends memory text to your own space in Sno's cloud for processing.

## Status

**Active.**
Pushed 2027-01-01 (GitHub API).
Latest release v2.7.17, published 2027-01-01.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=sno-ai/sno-station&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=sno-ai/sno-station&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=sno-ai/sno-station&type=date&legend=top-left" />
</picture>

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
- Eight-harness adapters on harnesses that move weekly is a maintenance bet, and the vendor's own framing ("not another AI memory tool") means scope may keep pulling toward a full workstation.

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
- [claude-mem](../claude-mem/index.md): the capture-and-compress leader bound to per-harness plugins; Sno Station is one store across eight harnesses with no compression bill, but no independent record behind it.

## Bottom line

**Recommended for engineers running two or more of the eight supported harnesses who want one encrypted memory with handoff and review, and who will treat every published number as the vendor's own until independent coverage exists.**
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
- 2026-12-11 - Recorded v2.5.0 and v2.6.0 (both December 11): v2.5.0 ships the December 6-to-10 pending batch (Grok and OpenCode join the squad, sharing the same memory, answering Reach, getting started, called, and woken by the other agents, reviewing and getting reviewed, and taking tasks under the quota check), and v2.6.0 adds the review-and-pairing policy file (reviews and pairs always cross vendors with a pair refusing same-vendor pairings, pinning, weighting, and fallback order across the six pickable agents: Claude Code, Codex, Antigravity, Grok, Hermes, and OpenCode, and a quota check before every agent gets work); the README's what-runs-today table still carries its 2026-11-24 six-column set, so the harness counts here and in the matrix moved from six to eight on the release notes' evidence; the push date refreshed to 2026-12-11.
- 2026-12-12 - Recorded v2.6.1 and v2.6.2 (both December 12): per-agent ordered model fallback lists (a model hitting its own weekly limit no longer takes the whole agent down, reviews still cross vendors now model by model so Antigravity reviews Claude's work on Gemini and never on Claude, OpenCode's free models count so work still goes out when the paid ones are spent, and `sno subscription-quota-check --write-routing` writes the routing file) and, in v2.6.2, an unnamed Claude Code model auto-detected from the settings default so a full weekly limit on another model no longer keeps it out of reviews and takeovers, with a review for work by a model nobody can place refused so it never lands on the author's own vendor; the newest-release lead moved from the stale v2.4.1 to v2.6.2 and the v2.5.0 and v2.6.x paragraphs landed in Status; the README's what-runs-today table still carries its 2026-11-24 six-column set; the push date refreshed to 2026-12-12.
- 2026-12-13 - Volatile re-verification: no release after v2.6.2; recorded the December 12-to-13 default-branch batch (six commits past the tag: Reach usage stats recording call, result, routine, approval, and failure cards with the Reach card contract listing them, a force-split never cutting an emoji in half, and the documentation and skill references pointed at agent-skills with localized link updates across German, Spanish, French, Russian, Japanese, Korean, and Chinese); the push date refreshed to 2026-12-13.
- 2026-12-15 - Recorded v2.7.0 and v2.7.1 (both December 15): the agent-run installer as the default path (`install sno.ai from GitHub` to Claude Code or Codex runs the installer, connects every agent on the machine, and finishes on its own, with Agent Native default so memory work runs on the models the agents already use and only usage counts leaving the machine, and the local search model in its own process releasing its memory after ten idle minutes) and hourly tasks keeping their chosen minute instead of slipping to the full hour (an existing task re-set once to get its minute back); the newest-release lead moved to v2.7.1 and the push date refreshed to 2026-12-15.
- 2026-12-17 - Volatile re-verification: no release after v2.7.1 and no default-branch commit past its tag; the pushed_at movement to 2026-12-17 is side branches; the push date refreshed to 2026-12-17.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched live (the repository, the raw README, the security doc, sno.ai and its pricing page re-read unchanged at Free $0, Plus $19, Max $199, the evals directory, the andrew.ooo review, and the HN search still finding no thread), with the README's commit history checked and the what-runs-today table re-read: the table was rewritten since its 2026-11-24 six-column set (last updated 2026-12-14) into a Part/Piece/Status list that names five released harnesses with Gemini marked not yet proven and Grok and OpenCode absent, recorded in Status, and the definition's harness list moved to the release-recorded eight; no release after v2.7.1 and no default-branch commit past its tag; no other facts changed.
- 2026-12-19 - Volatile re-verification: no release after v2.7.1 and no default-branch commit past its tag; the pushed_at movement to 2026-12-19 is side branches; the push date refreshed to 2026-12-19.
- 2026-12-20 - Recorded v2.7.2 (December 19, published after the December 19 pass read no release, the lead moved from v2.7.1): the interrupted-install recovery cut (a connection dropped mid-setup resumes or reports through `sno doctor` with the installer rerun when the command is missing, incomplete Grok connections detected with their missing hooks restored through `sno setup`, AGY reading the instructions it needs to recall what another agent saved, and `sno reach doctor --help` documenting how to check an agent's address and inbox).
- 2026-12-23 - Volatile re-verification: no release after v2.7.2; the pending batch past the tag is the December 19 docs commit explaining what Sno downloads, changes, and keeps on uninstall, with the turn-end-pickup fix recorded pending since the v2.7.1 era gone from the default branch (absent from v2.7.2's four commits and from the pending batch); the Status lead still names v2.7.2; the push date refreshed to 2026-12-23.
- 2026-12-26 - Volatile re-verification: recorded the v2.7.3 through v2.7.9 train (December 23 to 26, seven releases published after the December 23 pass read no release after v2.7.2, the lead moved): v2.7.3 starts each session from the squad's recently given rules and keeps long-task memory visible to Claude Code, v2.7.9 makes the install machine-name-independent (a Mac, a DESKTOP-style Windows box, or a generic laptop each get their agent mail address, and a stalled install resumes by rerunning the command), with v2.7.4 through v2.7.8 the intermediate cuts of the train; 14 commits sit past the v2.7.9 tag as of 2026-12-26; the push date refreshed to 2026-12-26.
- 2026-12-26 - Amended the train record after reading the v2.7.4 through v2.7.8 release bodies (left unread when the train was recorded; all five carry material squad features): v2.7.4 staggers a job's late timed tasks one conversation at a time, v2.7.5 lets Codex and Claude Code join on an API key with the standing rules restated at session start and unseen memories delivered per message, v2.7.6 lets an agent close the results, failure notices, and approvals another agent sends, v2.7.7 makes a task's reference the handle another conversation reads findings, progress, and the review through, and v2.7.8 makes a quota-blocked timed task retry hourly without duplicating its conversation.
- 2026-12-27 - Volatile re-verification: recorded the v2.7.10 through v2.7.13 train (December 27, four releases published after the December 26 pass read the train at v2.7.9, the lead moved, shipping the recorded 14-commit batch and more): the one-shared-memory-engine consolidation with per-agent copies dissolved and install retries (v2.7.10), Intel Mac and older-Linux support with the offline install and the capital-name routing fix (v2.7.11), the slow-connection resilience with resumable model downloads and stuck-install recovery (v2.7.12), and saves kept past an expired Claude or Codex login (v2.7.13); zero commits past the tag; the push date refreshed to 2026-12-27.
- 2026-12-29 - Volatile re-verification: no release after v2.7.13; one commit sits past the tag (December 27: a new event chain starting when the server holds other events under the same numbers); the push date refreshed to 2026-12-28.
- 2026-12-30 - Volatile re-verification: recorded the v2.7.14 and v2.7.15 train (both December 29, published after the December 29 pass read the train at v2.7.13, the lead moved, shipping the recorded single-commit batch and more): the install surviving networks that damage files with a second-place fetch and SHA-256-mismatch rerun guidance (v2.7.14), and OpenClaw actually saving what it is told to remember with the installer waiting out office download scanners (v2.7.15); zero commits past the v2.7.15 tag; the push date refreshed to 2026-12-30.
- 2026-12-31 - Volatile re-verification: recorded v2.7.16 (December 30, published after the December 30 pass read the train at v2.7.15, the lead moved): Codex joining the squad beside hooks you set yourself, Sno no longer stopping halfway when Codex carries your own prompt, agent, or tool hooks; zero commits past the tag; the push date stays the v2.7.16 release commit of 2026-12-30.
- 2027-01-01 - Volatile re-verification: recorded v2.7.17 (2027-01-01, published after the December 31 pass read the train at v2.7.16, the lead moved, zero commits past the tag): the turn-end pickup cut, an agent dying mid-job leaving its notes already written for another squad member to finish, shipping the fix the December 23 pass recorded as vanished from the default branch; the push date refreshed to 2027-01-01.

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [PLUR](../plur/index.md) - the other cross-harness shared store, plain YAML where this is encrypted and consolidated
- [agentmemory](../agentmemory/index.md) - the capture-based cross-agent server at the same one-store-for-all ambition
- [claude-mem](../claude-mem/index.md) - the single-harness capture-and-compress alternative
- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/sno-ai/sno-station - repository, Apache-2.0, created 2026-09-19 (GitHub API)
- https://raw.githubusercontent.com/sno-ai/sno-station/main/README.md - the squad model, the REM data-flow modes, the what-runs-today table, the forgetting design, and the self-run evidence pages
- https://raw.githubusercontent.com/sno-ai/sno-station/main/docs/security.md - the encryption design (SQLCipher v4-compatible, local DEK, 0600 key file) and the stated limits
- https://www.sno.ai - the product site: positioning, the three modes, company (Sno AI Corporation, California)
- https://www.sno.ai/en/pricing - the Free, Plus, and Max plans and the weekly allowance mechanics, as of 2026-10-28
- https://github.com/sno-ai/sno-station/releases/tag/v1.7.1 - the v1.7.1 notes as fetched 2026-10-29 (failed saves kept and retried under a cap, held turns of moved projects saved, startup cleanup); this URL now 404s like the earlier v1.6.0 one, the version-history deletion recorded in Status <!-- preflight-allow: https://github.com/sno-ai/sno-station/releases/tag/v1.7.1 -->
- https://github.com/sno-ai/sno-station/tree/main/evals - the evals directory (LoCoMo, Memora, r-at-5, sno-memory-bench, rerank runs), all self-run
- https://hn.algolia.com/api/v1/search?query=%22sno%20station%22&tags=story - the footprint scan finding no thread (2026-10-28), the missing-coverage record
- https://github.com/sno-ai/sno-station/releases/tag/v2.4.0 - the v2.4.0 release notes: Gemini joins your squad (published 2026-12-02)
- https://andrew.ooo/posts/sno-station-review-multi-agent-coding-squad/ - the one outside review (2026-11-18) the README links in its outside-review section since 2026-12-02: setup, privacy, limits, and a verdict calling it the most complete attempt at the two-vendors-one-team workflow
