---
title: Warp Agent CLI
created: 2026-08-30
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, coding-agents, harnesses, terminal, model-routing, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers comparing subscription-backed coding harnesses who know BYOK, MCP, and AGENTS.md,
  and who want to know whether Warp's agent stands on its own outside the Warp terminal.
---

The Warp Agent CLI is Warp's terminal agent unbundled into a standalone binary that runs in any terminal, with built-in model routing, cloud agents, and multi-agent orchestration.

**Warp is the first big terminal vendor to sell its agent separately from its own app, and that makes it the default enterprise answer unless you specifically want an open client.**

## What it is

Launched August 4, 2026, it is the same multi-model agent as Warp Terminal packaged as a CLI for Ghostty, iTerm2, VS Code, or the stock Windows and macOS terminals.
A Warp account is required, but the app is not.
It installs through a self-updating script or a Homebrew cask (`warp-agent-cli`).
Model routing is built in: frontier and US-hosted open-weight models from OpenAI, Anthropic, z.ai, and others, plus custom routers and bring-your-own inference.
Because it sits on Warp's terminal infrastructure, it muxes agent sessions natively, and cloud agents and multi-agent orchestration are first-class features.
Warp's Rust codebase is public under AGPL-3.0 at [warpdotdev/warp](https://github.com/warpdotdev/warp), about 65.4k stars as of 2026-10-11.

## Status

Active and freshly launched: announced August 4, 2026, with docs last updated November 30, 2026.
The launch thread reached 111 points on Hacker News (item 49171766).
Vendor traction is real: the terminal repository counts about 65.5k stars as of 2026-10-15, and Anthropic published a Warp engineering story on August 26, 2026.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=warpdotdev/warp&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=warpdotdev/warp&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=warpdotdev/warp&type=date&legend=top-left" />
</picture>

The CLI itself ships as a managed binary with no separate public repository.
Its release notes ride the terminal's changelog at docs.warp.dev rather than GitHub: the CLI-named entries ran from August 13 to September 16, 2026 (an inline `/usage` command showing plan, credit usage, and billing links on August 19, validated file-backed custom inference endpoints shared with the terminal on September 2), with one more landing since, the 2026.12.10 section's fix for a crash at the end of Warp Agent CLI runs when the run's terminal window had already closed (#16077), while the terminal train itself reached v0.2026.12.16.08.18 on December 16, 2026 (the changelog section dated December 17: reduced memory use restoring command history in existing conversations, reduced redundant repository downloads when loading Factory skills from prepared environments, the cloud agent setup guide and loading tips mentioning the Jira integration, and fixes for cloud agent setup commands failing in PowerShell, native agents missing structured MCP tool results, and agent follow-ups repeating command output after a conversation is restored) and the GitHub releases feed stops at its June 2026 tags (the default branch pushed 2026-12-30, GitHub API, as of 2026-12-30).
Warp has also opened a Factories line: factories-as-code cloud software factories (factory.yaml defining repos, agents, models, and approval gates) with evals, benchmarks, and self-improvement loops, now in early access with published pricing (pay-as-you-go factory usage at a 20% markup with no subscription, factory credits inside the Build, Max, and Business tiers) and up to $10,000 in free usage for select teams as of 2026-09-22; on 2026-12-01 the page still asked for early-access requests but no longer carried the markup or the free-usage figures, offering a call with a Factories specialist and free credits to teams of ten or more instead.
The line has one field report: WarpBench (September 2, 2026), a 30-task internal benchmark built by replaying Warp's own past factory runs, tested Opus 5, GPT-5 Sol, Gemini 3.7, Grok 4.6, and GLM 5.3 Flash on the Warp Agent harness and cut Warp's internal factory cost per completed PR from about $80 to about $30, with merge rate flat and internal task-compliance scores up from 69% to 87%, before a broader run promoted GPT-5.6 Sol to default implementation agent.
The benchmark run itself cost $2,130.57, and the $80-to-$30 figure is unreplicated vendor self-report, which third-party coverage flags as still needing outside proof.

## Strengths

- **Native session muxing plus cloud agents**: the terminal infrastructure shows, and orchestration is not a bolt-on.
- Runs in any terminal, so adoption does not require migrating off your current shell.
- Subscription economics work: included credits at API rates, BYOK, and even Supergrok subscription support.
- Enterprise surface is deep: SAML SSO, admin data controls, self-hosted cloud agents, and cross-harness memory in research preview.
- Documentation is excellent, with llms.txt and a markdown page behind every URL.

## Cautions

- **The client is a closed binary** even though the codebase is AGPL-3.0, and the script install self-updates outside your package manager.
- Usage flows through Warp's credit meter, so cost predictability depends on Warp's reload pricing and spend caps.
- HN reception was skeptical (why reimplement agents rather than host existing ones), and several commenters said the terminal itself regressed as AI features expanded.
- Your sessions, memory, and billing concentrate in one vendor, which is the point, and also the lock.

## Pricing

Free at $0 with CLI access, pay-as-you-go credit reloads, and BYO inference.
Build starts at $20/month ($18 annual) and now denominates its included usage in dollars, $20 of agent usage at API rates, where the page previously showed 1,500 credits.
Max starts at $200/month ($180 annual) with $200 of included agent usage, ten times Build, replacing the 18,000-credit display.
Business is $45/user/month annual ($50 monthly) with $20 of included usage per seat, SAML SSO, and BYOK.
Enterprise is custom, adding BYOLLM routing, self-hosted cloud agents, and cross-harness memory (research preview).
All tiers as of 2026-11-06 (re-verified unchanged against the live pricing page, most recently 2026-12-12); the dollar-denominated display replaced the credit-count display on the live pricing page.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-13 | All tiers | Baseline: Free $0 with BYO inference, Build from $20/mo ($18 annual, 1,500 credits), Max from $200/mo (18,000 credits), Business $50/user/mo, Enterprise custom. | [warp.dev/pricing](https://www.warp.dev/pricing) |
| 2026-10-08 | Build, Max, Business | The pricing page replaced credit counts with dollar-denominated included usage (Build $20, Max $200, Business $20 per seat) and displays annual-billing rates by default (Build $18/mo, Max $180/mo, Business $45/user/mo); the underlying monthly prices are unchanged from the baseline. | [warp.dev/pricing](https://www.warp.dev/pricing) |

## Compared to

- [Claude Code](../claude-code/index.md): the same subscription model; Claude Code has the deeper ecosystem, Warp has the orchestration and terminal pedigree.
- [Codex](../codex/index.md): open Apache-2.0 client with subscription usage behind it; choose Codex when auditability matters more than cloud orchestration.
- [OpenCode](../opencode/index.md): MIT and community-driven with pure BYOK; choose OpenCode when you want no vendor meter at all.

## Bottom line

**Recommended for teams that already buy developer tooling from a vendor and want agent sessions, cloud runs, and billing in one place.**
Not for BYOK purists, local-model users, or anyone whose policy requires an open client.
I think the CLI exists to follow developers who fled Warp's AI-heavy terminal for Ghostty and iTerm2, and the terminal stopped being the product the day the agent became it.

## Changes

- 2026-08-30 - Created in the candidate-pile sweep, recording the standalone agent binary, AGPL-3.0 codebase, and credit-meter pricing.
- 2026-09-06 - Added the Factories product line sentence and reference.
- 2026-09-12 - Noted the any-harness cloud beta.
- 2026-09-18 - Factories moved from closed early access to published pricing: pay-as-you-go factory usage at a 20% markup, factory credits inside the Build, Max, and Business tiers, and the $10,000 early-access allotment.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-10-07 - Added the warpdotdev/warp star history chart to the Status section.
- 2026-10-08 - Recorded the pricing page's restructure from credit counts to dollar-denominated included usage (Build $20, Max $200, Business $20 per seat, annual rates displayed by default) with monthly prices unchanged, and appended the matching Price history row.
- 2026-10-21 - Folded the WarpBench field report (September 2, 2026) into the Factories status line as ecosystem evidence: a 30-task replay benchmark on the Warp Agent harness cut Warp's internal factory cost per PR from about $80 to $30, an unreplicated vendor claim third-party coverage flags as still needing outside proof.
- 2026-10-29 - Rotation re-verification, re-fetching every cited reference (all live) and re-checking the live pricing page unchanged against the 2026-10-20 reading.
- 2026-11-06 - Rotation re-verification, re-fetching every cited reference (all live) and re-checking the live pricing page unchanged; the CLI docs' last-updated date moved to November 4, 2026.
- 2026-11-14 - Rotation re-verification, re-fetching every cited reference (all live) and re-checking the live pricing page unchanged; the CLI docs' last-updated date moved to November 11, 2026.
- 2026-11-20 - Rotation re-verification, re-fetching every cited reference (all live) and re-checking the live pricing page unchanged (Free $0, Build $20/$18, Max $200/$180 with $200 included, Business $45 annual and $50 monthly per seat with $20 included); the CLI docs' last-updated date moved to November 19, 2026.
- 2026-11-29 - Recorded the terminal repository's November 24 to 28 agent batch on its default branch (the CLI ships inside warpdotdev/warp with no separate repository): agent inbox batches delivered through shared ACP followup turns (#16939, reverted the same day and reapplied November 25), a run's declared outcome kept when a later turn fails (#16971), failed MCP tool calls recorded as errors in ACP conversations (#16995), the computer-use MCP server's upload environment forwarded to Codex over ACP (#16994), the multi-agent API retaining wait run IDs (#16987), agent-sdk fixes for environment-clone retries and handoff snapshots, git identity ensured for agent runs without forge credentials (#16992), and cut-only smart trimming for macOS computer-use recordings (#17010); the CLI docs' last-updated date moved to November 23, 2026.
- 2026-12-01 - Rotation re-verification, re-fetching every cited reference (all live): the newest feed tags remain the June 2026 prereleases and the default branch was pushed 2026-12-01.
- 2026-12-01 - Recorded where the CLI's release notes live: the terminal changelog at docs.warp.dev, its last CLI-named entry on September 16, 2026 (the inline `/usage` command on August 19, validated custom inference endpoints shared with the terminal on September 2), with the terminal train at v0.2026.11.18.08.17 (November 19) while the GitHub feed stops at its June tags; the docs' last-updated date moved to November 30, and the Factories page no longer carries the 20 percent markup or the $10,000 free-usage figures.
- 2026-12-03 - Rotation re-verification: the terminal changelog at docs.warp.dev re-read, its newest entry still v0.2026.11.18.08.17 (November 19, 2026) and its last Agent CLI-named entry still September 16, 2026 (the startup stop when team metadata cannot be refreshed), so the release chain is unchanged.
- 2026-12-04 - Recorded the terminal train reaching v0.2026.12.02.08.21 (December 2, 2026), the changelog's newest section, with its last Agent CLI-named entry still September 16, 2026 (v0.2026.09.16.08.27) and the GitHub feed still stopped at its June tags.
- 2026-12-08 - Volatile pass: the vendor changelog still ends at v0.2026.12.02.08.21 (December 2) and every price tier re-read unchanged on the live pricing page (Build $20, Max $200, Business $45 a seat annual and $50 monthly).
- 2026-12-12 - Terminal-train re-read through the changelog's plain-text feed: the newest section moved to 2026.12.10 (v0.2026.12.09.08.19, published December 9: cloud agents loading skill catalogs scoped to their working directory, agents using command activity signals to assess long-running commands, the reusable team invite links removed, and fixes for multiline prompts corrupted when starting or resuming Codex in PowerShell and Claude Code cloud agents missing Warp's system instructions when a run resumes an earlier session), with still no CLI-named entry since September 16, against docs.warp.dev/_llms-txt/changelog.txt.
- 2026-12-12 - Rotation re-verification, re-fetching every cited reference (all live): the pricing page re-read unchanged (Build $20 with $18 annual displayed, Max $200 with $180, Business $45 a seat annual and $50 monthly, dollar-denominated included usage), the launch thread still at 111 points, the Factories page still without the 20 percent markup or the $10,000 free-usage figures and still offering the specialist call, the WarpBench figures re-confirmed, and the terminal repository's default branch pushed 2026-12-12 while its releases feed stays at the June tags.
- 2026-12-13 - Refreshed the push date to 2026-12-13 (GitHub API), the changelog's newest section still 2026.12.10 with no CLI-named entry since September 16, against docs.warp.dev/_llms-txt/changelog.txt.

- 2026-12-16 - Refreshed the push date to 2026-12-16 (GitHub API), the changelog re-read this run still ending at the 2026.12.10 section with no CLI-named entry since September 16, against docs.warp.dev/_llms-txt/changelog.txt.
- 2026-12-18 - Refreshed the push date to 2026-12-18 (GitHub API), the changelog re-read this run still ending at the 2026.12.10 section with no CLI-named entry since September 16, against docs.warp.dev/_llms-txt/changelog.txt.
- 2026-12-23 - Terminal-train re-read through the changelog's plain-text feed: the newest section moved to 2026.12.17 (v0.2026.12.16.08.18, published December 16: reduced memory use restoring command history in existing conversations, reduced redundant repository downloads when loading Factory skills from prepared environments, the cloud agent setup guide and loading tips mentioning the Jira integration, and fixes for cloud agent setup commands failing in PowerShell, native agents missing structured MCP tool results, and agent follow-ups repeating command output after restoring a conversation), with a correction the re-read surfaced: the 2026.12.10 section reads today carrying a CLI-named entry beside the entries recorded December 12 (a crash fix at the end of Warp Agent CLI runs when the run's terminal window had already closed, #16077), so the no-CLI-entry-since-September-16 claim is corrected; pushed 2026-12-22, against docs.warp.dev/_llms-txt/changelog.txt.

- 2026-12-25 - Re-read the changelog's plain-text feed: the newest section still 2026.12.17 (v0.2026.12.16.08.18) with no newer section since the 2026-12-23 read, and the terminal repository pushed 2026-12-24 (GitHub API), against docs.warp.dev/_llms-txt/changelog.txt and the GitHub API.
- 2026-12-27 - Re-read the changelog's plain-text feed: the newest section still 2026.12.17 (v0.2026.12.16.08.18) with no newer section since the 2026-12-25 read, and the terminal repository pushed 2026-12-26 (GitHub API), against docs.warp.dev/_llms-txt/changelog.txt and the GitHub API.
- 2026-12-30 - Re-read the changelog's plain-text feed: the newest section still 2026.12.17 (v0.2026.12.16.08.18) with no newer section since the 2026-12-27 read, and the terminal repository pushed 2026-12-30 (GitHub API), against docs.warp.dev/_llms-txt/changelog.txt and the GitHub API.
- 2027-01-01 - Re-read the changelog's plain-text feed: the newest section still 2026.12.17 (v0.2026.12.16.08.18) with no CLI-named entry past the recorded train, and the terminal repository pushed 2026-12-31 (GitHub API), against docs.warp.dev/_llms-txt/changelog.txt and the GitHub API.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where this lands in the harness layer
- [Surface Feature Matrix](../../surfaces/surface-feature-matrix/index.md) - the terminal-versus-CLI-versus-editor treatment
- [Claude Code](../claude-code/index.md) - the subscription platform it competes with directly
- [Codex](../codex/index.md) - the open-client subscription alternative
- [OpenCode](../opencode/index.md) - the MIT counterpoint

## References

- https://www.warp.dev/blog/introducing-the-warp-agent-cli-coding-agent - launch post: scope, model routing, session muxing, cloud agents
- https://www.warp.dev/pricing - tiers, credits, and enterprise features, re-checked 2026-12-12
- https://docs.warp.dev/agents/cli - CLI overview and documentation structure
- https://docs.warp.dev/agents/cli/quickstart.md - install methods, account requirement, self-update behavior
- https://docs.warp.dev/_llms-txt/changelog.txt - Warp release notes by year, the llms.txt changelog the CLI's entries ride: Warp Agent CLI items from August 13 to September 16, 2026, the 2026.12.10 section's crash fix for Warp Agent CLI runs (#16077), and the terminal train through v0.2026.12.16.08.18 (the section dated December 17, 2026), read 2026-12-01, re-read unchanged 2026-12-03 and 2026-12-12, the CLI-named crash entry recorded 2026-12-23, and re-read 2026-12-29 and 2026-12-30
- https://github.com/warpdotdev/warp - codebase state, AGPL-3.0 license, stars as of 2026-10-11
- https://claude.com/blog/how-warp-builds-self-improving-agents-on-claude - Anthropic's account of Warp's agent engineering
- https://news.ycombinator.com/item?id=49171766 - launch thread, 111 points, community reception
- https://www.warp.dev/factories - the Factories product line: factory.yaml, evals and self-improvement, early access pricing
- https://www.warp.dev/factories/benchmarks/warpbench - the WarpBench field report: the 30-task replay benchmark, the model mix, the $80-to-$30 cost-per-PR result, and the GPT-5.6 Sol follow-up (fetched 2026-10-21)
- https://runtimewire.com/article/warp-factory-benchmarks-test-coding-agents-historical-tasks - third-party coverage flagging the WarpBench cost claim as vendor-reported and still needing outside proof (fetched 2026-10-21)
