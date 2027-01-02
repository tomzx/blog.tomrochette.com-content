---
title: OpenResearch
created: 2026-10-05
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, automated-research, open-source, autoresearch, multi-agent, alphaXiv]
readability: 3
audience_notes: >
  Engineers who want to run autonomous research loops on their own coding agents, repositories, and compute.
  Assumes you know what a git worktree, an experiment harness, and a coding agent are.
---

OpenResearch is alphaXiv's MIT-licensed, local-first workspace that turns Claude Code, Codex, OpenCode, Cursor, or Google Antigravity into research agents with isolated worktrees, a git-native experiment tree, and an autonomous mode that proposes, runs, and selects its own next experiments.

**OpenResearch is the first entry in this category an engineer can run end to end today: the loop, the lineage, and the compute all live on your machine, which makes it the engineering-grade implementation of the Agon lineage rather than a paper artifact.**

## What it is

A desktop app (macOS, Windows beta, Linux AppImage) plus the `orx` CLI, built by alphaXiv, the company behind the arXiv discussion layer.
Each research direction gets its own agent session in an isolated git worktree, and every run archives an immutable snapshot of its recorded commit, so experiments form a lineage tree instead of a scrollback buffer.
The autonomous mode runs the full loop: propose an idea, change the code, launch an experiment, inspect the evidence, and decide what to try next, with multiple agents exploring directions in parallel.
Runs execute locally, over SSH, or on Slurm, Kubernetes, Ray, Hugging Face Jobs, Modal, or Tinker, or on OpenResearch's own compute marketplace, which aggregates provider offers and bills at provider rates.
The agent-facing surface is first-class: `orx install-skills` installs a skill into supported agents, and the repository ships SKILL.md, SYSTEM_PROMPT.md, AGENTS.md, and CLAUDE.md in-tree.

## Status

**Active.**
Last pushed 2027-01-01.
Issues and pull requests still being opened: 121 open (50 issues and 71 pull requests by the search API), as of 2027-01-01.
Latest release v0.3.0, published 2026-12-22.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=alphaXiv/OpenResearch&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=alphaXiv/OpenResearch&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=alphaXiv/OpenResearch&type=date&legend=top-left" />
</picture>

## Strengths

- The loop is inspectable end to end: worktrees, experiment lineage, and archived commits are all plain git a human can diff.
- Harness-agnostic (five agents) and compute-agnostic (laptop to Slurm to a provider marketplace), so the loop is not locked to one vendor.
- Local by default: a SQLite store on 127.0.0.1, coarse opt-out telemetry tied to a random installation ID, and no telemetry from source builds.
- It treats evidence as a first-class artifact, keeping logs, diffs, files, and results tied to the run that produced them.

## Cautions

- The README's own security note is the sharpest critique available: the remote mode's service binds to loopback with no application-level authentication, so other users on that host can reach it.
- No independent evaluation of the autonomous loop exists; with zero HN comments there is no third-party read on how often the loop's decide-what-to-try-next step is actually good.
- Young and churny: a 0.2.x codebase releasing every few days, and the README's own unsigned-installer and unsigned-CLI warning dropped on December 9 (#1335), leaving the signing state undocumented.
- The compute marketplace adds an account, a prepaid organization balance, and a billing relationship on top of the local-first story, and a non-positive balance terminates running hosted instances.

## Pricing

Free and open source under MIT.
The optional compute marketplace and managed compute bill at the underlying provider rate with no OpenResearch markup, prepaid through an organization balance, so no OpenResearch prices are stated.

## Compared to

- [Agon](../agon/index.md): both run producer loops toward experiments and papers; Agon is a Claude Code plugin surface meant to run unattended, OpenResearch is an app-grade workspace with experiment lineage where you steer per direction. Choose Agon to study loop failure modes, OpenResearch to run loops on your own repos and GPUs.
- [OpenAI Deep Research](../openai-deep-research/index.md): the productized prose loop with no code execution; OpenResearch runs experiments and produces artifacts, and costs compute instead of a subscription.
- [Pion](../pion/index.md): the other loop judged by outcomes, closed and operator-run; OpenResearch is the open mirror whose operator is you, with an evidence tree instead of a bank account as the judge.

## Bottom line

**Recommended for engineers and researchers who want the autonomous-research loop running on their own agents, repositories, and compute today, with every intermediate artifact inspectable in git.**
Not for anyone who needs a supported product, a security-reviewed remote deployment, or independently validated autoresearch results, none of which exist yet as of 2026-10-05.

## Changes

- 2026-10-05 - Created.
- 2026-10-07 - Added the alphaXiv/OpenResearch star history chart to the Status section.
- 2026-10-10 - Recorded the v0.2.18 release (October 9) and refreshed the volatile counts.
- 2026-10-12 - Refreshed the volatile counts; v0.2.18 remains the latest release.
- 2026-10-23 - Refreshed the status: v0.2.21 (October 23) the latest release, its train widening the Trackio integration to Spaces, Hugging Face runs, and orx metrics and making the SSH and Slurm storage root configurable, with the fork and open-issue counts moved.
- 2026-10-28 - Refreshed the status: v0.2.22 (October 28) the latest release, its train adding permanent experiment delete, shared SSH monitoring with backoff, stable and canary desktop update channels, openresearch:// paper deep links on macOS, and a CITATION.cff acknowledgment in orx-paper, with the fork and open-issue counts moved.
- 2026-10-31 - Recorded the v0.2.23 release (October 31), its 32-commit train shipping native skill discovery for every supported agent, openresearch:// deep links on Windows and Linux, keyboard navigation and application menus, a shared Base UI dialog system, oh-my-pi among the preconfigured coding agents, and desktop polish, with the push and open-issue counts moved.
- 2026-11-07 - Recorded the v0.2.25 release (November 7) and its November 5-7 train: project sharing as `.orx` files and openresearch.sh publish links, alphaXiv sign-in onboarding, workspace-wide chat history search, trusted-LAN `orx up`, orx-host rented boxes, and the Windows SSH and snapshot fixes, with the push date moved.
- 2026-11-11 - Recorded the v0.2.26 release (November 10): the 14-PR train's Antigravity-over-ACP fixes (runs, tool rows, approvals, one-shot requests), ACP token capture, the stale-plan steering unblock, AppImage session-environment preservation, the Hugging Face timeout record, and the chat-display fixes, with the November 10-11 post-release commits (the new engine under every experiment, optimistic UI writes, ask-before-quit, gzip CLI archives, Claude background-task recording) behind the push-date move.
- 2026-11-14 - Recorded the v0.2.27 release (November 13), which shipped the November 10-11 commits the last refresh read as post-release work (the new engine under every experiment, optimistic UI writes, ask-before-quit, gzip CLI archives, Claude background-task recording) beside alphaXiv sign-in from SSH hosts, Slurm QoS and sbatch options, managed agent installs with an add-agent wizard, and the stale-lease and Windows sign-in fixes, with the November 13-14 post-release commits (OpenCode 2 setup without the GitHub rate limit, keep-awake for local runs, run-waiting explanations, detached-SSH reconnection, exact HF and Modal log resumes, chat-autonomy telemetry, the plan-limits sidebar, Rapid-MLX) behind the push-date move, and the open-issue count moved to 42.
- 2026-11-15 - Volatile re-verification: recorded the November 14-15 post-release commits (model-picker keyboard navigation, OpenCode process-group termination with active-turn shutdown) behind the push-date move and the fork count at 559, v0.2.27's release notes re-checked the same pass per the post-release ruling with none of the described commits shipped in them.
- 2026-11-18 - Volatile re-verification: recorded the November 16-18 post-release wave (settings tabs and project settings, OpenCode 2-only Auto mode, commit-scope chat titles, OpenCode event-stream output, agent install diagnostics, steer retention, env-var request cards, chats without a project, the Working-and-Done inbox sidebar) behind the push-date move, with v0.2.27 still the latest stable release and the open-issue count at 46.
- 2026-11-20 - Volatile re-verification: recorded the v0.2.28 release (November 18 14:15 UTC), which shipped the November 14-16 fixes and the November 16-18 wave the last two refreshes had read as post-release work beside Antigravity ACP chat cleanup, Rust toolchain targets, SSH remotes saved from a pasted ssh command, automatic ACP approvals, IEC-unit byte sizes, artifacts redefined as project-wide deliverables, and grouped model tiers, and the November 18-20 post-release wave (experiment progress monitoring and visualization, chat turns resumed after a quit, the one-list inbox as the sidebar default, a chat width setting, run charts edited from a context menu, run durations in experiments, breadcrumbs back from a sub-agent chat, Stop holding run results and chat news, sidebar hover cards for live runs, remote runs kept until their signals settle, OpenAlex URLs resolved with a trailing slash, canary at canary-20261120.4), with the push date moved to November 20, forks at 572, and the open-issue count at 52.
- 2026-11-22 - Volatile re-verification: recorded the v0.2.29 release (November 21 04:42 UTC), whose 59-PR train shipped the November 18-20 wave the last refresh read as post-release work beside its own batch (the Vietnamese locale, tool rows opening from anywhere, stale-model-nudge skips, no API-price cost on Claude subscriptions, every-word chat search, Claude bypass-permission confirmation as root, agents messaging any chat, disconnected machines kept in the switcher, and the AppImage and Linux host fixes among them), and the November 21-22 post-release commits (per-project settings, crash-safe chat-to-project moves, telemetry off for alphaXiv sign-ins), with the push date moved to November 22, forks at 595, and the open-issue count at 54.
- 2026-11-24 - Rotation re-verification, the note's first: every cited URL re-fetched, with the Trendshift page serving a Cloudflare challenge to curl, webfetch, and headless Chromium while the domain root served 200, so its 2026-10-05 reading stands unre-fetched; recorded the site's two newer pages, the Rankings feed of daily model usage on OpenResearch and the Evals page of research-agent benchmark leaders.
- 2026-11-24 - Volatile re-verification: recorded the v0.2.30 release (November 22 21:40 UTC), whose 5-PR train shipped the November 21-22 post-release commits the last refresh read in place (per-project settings, crash-safe chat-to-project moves, telemetry off for alphaXiv sign-ins) beside the fix that stops Claude usage being re-counted on resume, with the November 23-24 post-release work a single commit pricing Modal runs from what Modal billed, the push date moved to November 24, forks at 598, and the open-issue count at 52.
- 2026-11-29 - Volatile re-verification: recorded the four November 26 unreleased commits (prompt-cache-expired chat compaction, Hugging Face Jobs in a chosen organization, the status report marked read, and the update popup held still), the push date moved to November 26, v0.2.30 still the latest release.
- 2026-12-01 - Volatile re-verification: recorded the unreleased November 30 to December 1 commits on main (steered Antigravity turns and queued entries, agents stopped when an update applies, every machine's chats in the inbox, remote setup on free models, canary update checks, and the experiment page's run section); no new release.
- 2026-12-03 - Volatile re-verification: recorded the v0.2.31 release (published 2026-12-02 21:05 UTC, its notes listing 68 pull requests back to #1179) and the unreleased December 2-3 commits on main (research swarms, agents delegating by default, separate agent and compute spend limits, and a compute catalog); the trendshift page met a 403 wall and keeps its citation with the wall recorded.
- 2026-12-05 - Volatile re-verification: recorded the v0.2.32 release (published 2026-12-03 22:49 UTC, its notes listing 13 pull requests from #1238 to #1291), which shipped the December 2-3 batch the last refresh read as unreleased, and the eighteen unreleased December 3-5 commits on main (the swarm director skill and swarm tracking, the store moved to Diesel and `store.db`); the skills-change respawn fix (#1188) leaves the unreleased line, since it sits inside v0.2.31's pull request list; the open-issue count moved to 57.
- 2026-12-07 - Volatile re-verification: recorded the December 7 fix that keeps Claude working past a Fable limit (#1324, per-model limits now holding the account only when a window is also rejected and credits refusals never holding it), the nineteenth unreleased commit since v0.2.32, the push date moved to December 7, the open issue and pull request count re-read at 69, and the canary release updated 05:37 UTC December 7, with v0.2.32 still the latest stable release.
- 2026-12-10 - Volatile re-verification: recorded #1335 (the READMEs' unsigned-installer and unsigned-CLI note dropped, December 9) as the twentieth unreleased commit past v0.2.32 and rewrote the signing caution whose README grounding the commit removed, with the push date moved to December 9, v0.2.32 still the latest stable release.
- 2026-12-14 - Volatile re-verification: the open issue and pull request count re-read at 96 (57 issues and 39 pull requests by the search API, against 69 on December 7), and the 2026-12-14 pushed_at traced through the events API as branch, issue, watch, and fork traffic with no default-branch commit; the unreleased line stands at #1316 (December 12) and v0.2.32 still the latest stable release.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched (all live except trendshift, still behind its 403 wall, citation kept), the site claims spot-checked (the Rankings feed's last-updated moved to December 15, the Evals leaders re-read with Copilot Fusion now leading Terminal-Bench Science and an OpenResearch Intelligence Index added), the open counts moved to 92 (56 issues and 36 pull requests by the search API), the thirteen December 15 commits recorded as unreleased (newest 06:37 UTC), and the canary tag's ref re-read pointing at that head.
- 2026-12-16 - Volatile re-verification: recorded the seventeen December 15 afternoon to December 16 commits as unreleased (the OpenAI-key Codex setup, the + menu replacing the workspace nav box, whole HTML files in their own frames, the Cmd+T New tab menu, the sub-agent answer-resend fix, and the chat-resume failure-notice clear among them), the open counts moved to 94 (57 issues and 37 pull requests by the search API), and the canary tag's ref re-read at the December 16 head (fe48d4b).
- 2026-12-17 - Volatile re-verification: recorded the eleven December 16 evening commits (#1401, #1404 to #1408, #1412 to #1416) and the four December 17 commits (newest 03:30 UTC December 17) as unreleased past v0.2.32, the open counts moved to 90 (55 issues and 35 pull requests by the search API), and the canary tag's ref re-read at the December 17 head (dcbfd2c).
- 2026-12-18 - Volatile re-verification: recorded the twenty December 17 late to December 18 commits as unreleased past v0.2.32 (Kiro CLI added as a supported agent #1317, Markdown editing in the rendered preview #1320, chat-transcript turn dates #1328, the question-dock sizing and containment fixes, run logs preserved on directory moves #1349, and the e2e and CI hardening batch), the open counts moved to 63 (42 issues and 21 pull requests by the search API, against 55 and 35 on December 17), and the canary tag's ref re-read at the December 18 head (4f097c3).
- 2026-12-19 - Volatile re-verification: recorded the ten December 18 evening to December 19 commits as unreleased past v0.2.32 (the wry 0.57.4 update stopping the macOS attach-file crash #1454, the hill-climb progress and gridded run charts #1450 and #1452, the unknown-usage-limit queue release #1451, researching kept between messages #1445, list-view project sharing #1446, and the lint, composer-output, and playbook fixes), the push date moved to December 19 with the open counts restated (56 by the repository API, 41 issues and 15 pull requests by the search API), and the canary tag's ref re-read at the December 19 head (ba4bf94).
- 2026-12-20 - Volatile re-verification: recorded the December 20 pair (the held-queue chat moved into its new project #1472 and the bold-italic highlight fix #1473) as unreleased past v0.2.32, the open counts restated (72 by the repository API, 48 issues and 24 pull requests by the search API), the push date moved to December 20, and the canary tag's ref re-read at the December 20 head (69ebeef).
- 2026-12-22 - Volatile re-verification: recorded the seven December 21-22 commits as unreleased past v0.2.32 (keep-researching autonomy #1485, in-chat failure placement #1484, the moved-data-dir store fix #1482, the keeper race and SSH desktop fixes #1481 and #1449, the sidebar-row match #1480, and remote-connection stability #1455), the open counts restated (83 by the repository API, 52 issues and 31 pull requests by the search API), the push date moved to December 22, and the canary tag's ref re-read at the December 22 head (e47a3f9).
- 2026-12-23 - Volatile re-verification: recorded v0.3.0 (published 22:47 UTC December 22, its notes listing 147 pull requests from #1269 to #1507), which shipped the December 21-22 batch and the unreleased stretch back to v0.2.32 under the count-with-range ruling, the six December 23 commits as unreleased past it, the canary ref at fb1d3c7, and the open counts restated (90 by the repository API, 52 issues and 38 pull requests by the search API); the matrix Surface cell moved to v0.3.0.
- 2026-12-25 - Volatile re-verification: recorded the December 24-25 batch of twelve unreleased commits past v0.3.0 (upload connection retention #1546, stuck-machine work continuation #1544, remote-machine fixes #1543, sub-agents opened in tabs #1542, Antigravity steer retention #1541, password and 2FA sign-ins #1539, the e2e port fix #1540, update offers #1538, Codex's own Windows sign-in #1483, drafts and sends kept across a reload #1530, live usage for every machine and run #1296, and the agent-wait update fix #1537), the canary ref re-read at the December 25 head (82370cd), the push date moved to December 25, and the open counts restated (93 by the repository API, 48 issues and 45 pull requests by the search API).
- 2026-12-26 - Volatile re-verification: recorded the December 26 chore commit (#1518, naming the two agent homes) unreleased past v0.3.0, the canary ref re-read still at the December 25 head (82370cd), the push date moved to December 26, and the open counts restated (101 by the repository API, 48 issues and 53 pull requests by the search API, against 48 and 45 on December 25).
- 2026-12-28 - Volatile re-verification: the 2026-12-28 pushed_at read as branch traffic with no commit and no push event behind it, the canary ref re-read still at the December 25 head (82370cd) with the December 26 chore unreleased past it, v0.3.0 still the latest stable, and the open counts restated (114 by the repository API, 51 issues and 63 pull requests by the search API, against 48 and 53 on December 26).
- 2026-12-29 - Volatile re-verification: recorded the December 28 evening and December 29 batch of twenty-three commits (newest 07:06 UTC December 29: Git-history rewrite prevention #1534, long Codex chats kept from hanging #1586, Hugging Face jobs looked up by label #1595, forgotten Slurm runs ended #1599, the Windows Git install unhang #1601, run source streamed instead of stored tars #1532, and the ui/src reorganization #1607 among them), the canary ref re-read advanced to that head (d928797), and the open counts restated at 126 (50 issues and 76 pull requests by the search API, against 51 and 63 on December 28).
- 2026-12-30 - Volatile re-verification: recorded the December 29 evening and December 30 batch (the subagent-chat responsiveness fix #1644, the swarm board and file viewer split #1630, the markdown preview and shell steps split #1629, SSH split out of the remote crate #1642, the Windows stdin hang fix #1604, and the run-crate boundaries and inline-Tailwind chores among them), the canary tag's ref re-read advanced to that head (66a48da), the open counts restated at 140 (51 issues and 89 pull requests by the search API, against 50 and 76 on December 29), and the push date moved to December 30.
- 2027-01-01 - Volatile re-verification: recorded the December 31 and January 1 batch (the Grok Build 2.0 move with Cursor dropped #1650, OpenCode 401s stopped with agents split from models #1641, the 4,096-token cap lifted #1663, uv installed where experiments run #1665, and the reports skill replaced with one line #1666, beside the code-splitting chores), the canary tag's ref re-read advanced to the January 1 head (2e3b04f), and the open counts restated at 121 (50 issues and 71 pull requests by the search API, against 51 and 89 on December 30).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Agon](../agon/index.md) - the paper-artifact loop OpenResearch turns into a runnable workspace
- [Karpathy Autoresearch](../karpathy-autoresearch/index.md) - the founding loop this product industrializes
- [OpenAI Deep Research](../openai-deep-research/index.md) - the productized, prose-only counterpart
- [Pion](../pion/index.md) - the closed loop whose judge is a bank account
- [Automated Research Feature Matrix](../automated-research-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/alphaXiv/OpenResearch - README: harness support, the autoresearch loop, worktrees, experiment tree, run-anywhere list, telemetry policy, local-first store, and the remote no-auth admission (fetched 200, 2026-10-05)
- https://api.github.com/repos/alphaXiv/OpenResearch - created and push dates, open-issue and pull-request counts, and the MIT license (fetched 200, 2026-11-14, 2026-11-20, 2026-11-22 and 2026-11-24)
- https://api.github.com/repos/alphaXiv/OpenResearch/releases - the releases listing behind the latest-release Status line, with the canary prerelease channel beside it (fetched 200 through the authenticated API, 2026-12-05)
- https://openresearch.sh/ - positioning ("autoresearch on your machine"), the alphaXiv project attribution, and the compute marketplace (fetched 200, 2026-10-05)
- https://openresearch.sh/docs - the compute marketplace overview: provider comparison, provisioning, and the orx CLI (fetched 200, 2026-10-05)
- https://openresearch.sh/docs/billing - provider-rate pass-through with no markup, prepaid balances, and zero-balance termination (fetched 200, 2026-10-05)
- https://api.github.com/search/issues?q=repo:alphaXiv/OpenResearch+type:issue+state:open - the open-issue and pull-request searches behind the Status counts (fetched 200 through the authenticated API, 2026-12-18)
- https://hn.algolia.com/api/v1/search?query=%22OpenResearch%22 - the near-absent HN footprint behind the no-third-party-read caution (fetched 200, 2026-10-05)
