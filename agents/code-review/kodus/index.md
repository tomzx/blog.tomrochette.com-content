---
title: Kodus
created: 2026-08-30
updated: 2026-12-05
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, code-review, ai-review, open-source, developer-tools]
readability: 3
audience_notes: >
  Engineers and engineering leads evaluating self-hostable or open-source AI reviewers,
  comfortable reading a dual license and comparing a BYOK platform fee against per-seat SaaS.
---

Kodus is an open-source AI code reviewer named Kody (AGPL-3.0 plus a commercial enterprise-edition dual license) that reviews pull requests on GitHub, GitLab, Bitbucket, Azure Repos, and Forgejo/Gitea, self-hosted or via Kodus Cloud, with whatever model you bring.

## What it is

**The pitch is control: your model, your keys, your costs, with zero markup on tokens.**
The README frames Kody as learning your team's workflow and reviewing for quality, security, and performance, with custom rules written in plain language.
Surfaces are PR comments on five git providers (GitHub, GitLab, Bitbucket, Azure Repos, and Forgejo/Gitea per the docs and homepage FAQ), a CLI for local and CI runs, and Kodus Cloud (app.kodus.io) for teams that do not want to operate it.
BYOK covers OpenAI, Anthropic, Google Gemini, Vertex AI, Novita, and any OpenAI-compatible endpoint, and the README names Claude, GPT-5, Gemini, Llama, GLM, and Kimi as options.

## Status

**Active and small: commits this week, with 1,461 stars and 172 forks as of 2026-10-11.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=kodustech/kodus-ai&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=kodustech/kodus-ai&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=kodustech/kodus-ai&type=date&legend=top-left" />
</picture>

The repo (kodustech/kodus-ai) was created March 28, 2025 and was pushed to on December 5, 2026, on side branches, with main's latest commit landing December 5 (the #2900 merge, a business-logic fix to the standing verdict after review).
Releases keep coming: the November 30 batch (2.2.19, web-1.2.16, selfhosted-2.2.13, mcp-manager-2.1.9) sizes the prompt by the diffs it actually sends, adds a setting to answer only an explicit mention, explains on the PR when Kody skips an author without a license, concludes the check as skipped when the organization's API key is out of credits, keeps line-less rule findings at pull-request level, keeps a finding on a file with no hunks on the PR, and sends the CLI's `--fail-on` message to stderr so `--format json` stays valid JSON, then the November 22 batch (2.2.18, web-1.2.15, selfhosted-2.2.12, mcp-manager-2.1.8) adds a deep scan of a whole repository with its findings filed in Kody Issues, specialist agents on the pull-request timeline, PR risk routing and approval policies configured from the CLI, monthly auto top-up limits, and GitLab webhooks resolved on the instance that sent them, then the November 19 hotfix pair (2.2.16: a non-blocking Azure diff, a stall watchdog, and two catastrophic regexes fixed, and 2.2.17: stopping the worker freezes behind the health-check kills, a secret-file grep filter that ran quadratic on long lines made linear with 2,000-character cuts, a 250-millisecond bound per Kody rule detector, and a stall watchdog warning at 20 seconds and alerting at 75), then the November 17 batch (2.2.15, web-1.2.14, selfhosted-2.2.11) makes the implementation check decide each suggestion's status from what the suggestion asked for and record what could not be decided, pairs its eval cases on every model, and supports Ubuntu 26.04 in the Playwright e2e suite, 2.2.14 (November 12) is a hotfix that resolves Forgejo webhooks on the instance that sent them, and the November 9 batch before it (2.2.13, web-1.2.13, selfhosted-2.2.10, cli-v0.4.22, mcp-manager-2.1.7) taught custom agents to say when they are failing and offer cited files and to read skills and docs from the rules repository, queued sandbox capacity per worker and E2B plan behind a circuit breaker for degraded sandbox infrastructure, landed security-review follow-ups for the 2.2.10 hotfix, and gave the CLI logged-in dashboard commands (token-usage totals with per-day, per-PR, per-developer, per-run, and per-model breakdowns, cockpit productivity metrics, and custom-agent management, behind `kodus auth login`), 2.2.12 (November 5) fixed GitHub App linking by logging the failing step and skipping null installations, the November 3 batch (2.2.11, web-1.2.12, selfhosted-2.2.9, mcp-manager-2.1.6) gave a second OpenAI-compatible endpoint its own BYOK key, made context-needing Kody Rules evaluate on Azure Repos, and carried proactive MCP hints in tool _meta, and the October 29 batch before it (2.2.9, web-1.2.10, selfhosted-2.2.7, mcp-manager-2.1.5) had added conditional PR approval keyed on historical code-area risk, auto-paused ignored and noisy Kody rules, a new finding dedup, and an EE-license clarification of Community self-hosted production rights.
Main carries an unreleased batch merged November 25: the fixed outbound IP for review sandboxes becomes an opt-in organization setting on Teams and Enterprise (#2693), and Kody's change request now leaves once its critical findings are fixed (#2697).
A second unreleased fix batch merged November 28 (pull requests #2793 to #2805): the review sandbox's hold keeps the tool-schema token estimate and a held call's commands after release are no longer a use after it, a shared per-minute LLM limit waits each named window, the BYOK Custom choice keeps its reasoning override beside MiniMax M3 temperature and M3.1 thinking levels, the self-hosted api container receives each LLM value as configured through docker compose, and an explicit @kody in a Forgejo review thread gets an answer.
Two more unreleased batches have merged since: December 2 brought the workflow fix freeing jobs held by unfinished messages and trimming old CLI review payloads (#2870) and the Git-connections QA pass (#2871: the trial unlock counting the largest connected organization instead of a sum, the plan page, Cockpit, token usage, and roles following the selected connection, and a pull-request list readable without a repository), and December 3 brought an export of pull request licenses and workspace members as CSV (#2841) and the backend test suite sharded in four (#2883); no release has followed the November 30 batch.
Funding: I could not verify any funding round from a primary source, so I record none.
The community footprint is thin, and I state that as a finding: five HN launches between 1 and 5 points, the largest being a 5-point Show HN for the CLI (47248299, March 4, 2026) and a 4-point one for the AGPL/BYOK repositioning (48049508, May 7, 2026).
A Discord community exists, but I found no independent reviews or benchmarks corroborating the quality claims.

## Strengths

- **Model-agnostic BYOK with a published zero-markup price calculator, which no incumbent in this category offers.**
- Forge breadth matches the category's widest: GitHub, GitLab, Bitbucket, Azure Repos, and Forgejo/Gitea, the same five-provider spread PR-Agent covers.
- Real self-hosting, with a deploy guide and a documented one-heartbeat-per-day anonymous telemetry opt-out.
- **The vendor now publishes measurements instead of only claims: CodeReviewBench scores models on actual PR diffs (30 PRs, 236 confirmed bugs as of 2026-12-04, best Balanced-mode recall 53.8 percent and best Heavy recall 58.9 percent, both by Kimi K3.1 Pro, every scorecard versioned in a repo), the State of AI Code Review report analyzes 180,739 production suggestions (71.8 percent of flagged PRs merge with a flag open), and a tools benchmark runs Kody against CodeRabbit, GitHub Copilot, and Cursor on the same 38 known-issue PRs with Kody first at 30 of 38 and every run's PR public, all under a stated vendor-run disclosure.**
- CLI plus CI/CD support puts review in the pipeline, not just in PR comments.

## Cautions

- **The dual license has teeth: anything under ee/ paths is commercially licensed, so the AGPL guarantee is narrower than the badge suggests.**
- No verifiable funding and a thin community footprint make bus factor and longevity open questions.
- Quality claims ("reviews like your senior dev wrote them") are vendor marketing; CodeReviewBench is vendor-run and single-harness by its own disclosure, the tools benchmark is vendor-run and self-favoring (Kody leads every severity band, and its methodology text contradicts itself, nine selected PRs in one paragraph, 38 analyzed in the results), so none of it fills the independent-benchmark gap.
- Self-hosting transfers model cost and operations to you, which is the point, but it is a real cost.

## Pricing

**Open core with a free tier, a BYOK developer fee, and a transparent no-markup pledge, as of 2026-10-11.**
The tiers changed in early September 2026: Community is free for indie devs and small teams (self-hosted or hosted, up to 10 Kody rules), Teams BYOK is $10 per developer per month ($8 effective when billed annually) plus your raw token costs with unlimited rules and plugins, and Enterprise is custom with SSO, RBAC, SOC 2, and dedicated support.
The BYOK calculator keeps the no-markup FAQ commitment and prices example stacks (for example $450 per month for 30 developers on Gemini Pro or ChatGPT 5.1).
A Kody Pilot Program banner offers 30 to 100 percent discounts for startups, open-source projects, and teams in countries with weaker currencies, as of 2026-10-25.
Self-hosting under AGPL-3.0 is free, minus your own model bills.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09 | All tiers | Early-September tier restructure: Community free (up to 10 Kody rules), Teams BYOK $10/dev/mo ($8 annual) plus raw tokens, Enterprise custom; self-hosting free under AGPL-3.0. | [kodus.io/pricing](https://kodus.io/pricing/) |

## Compared to

- [CodeRabbit](../coderabbit/index.md): the funded, polished default; choose Kodus when model choice, cost transparency, or self-hosting outranks polish.
- [OpenCodeReview](../open-code-review/index.md): the other OSS, bring-your-own-model path, Apache-2.0 and CLI-first where Kodus is AGPL and PR-app-first.
- [Greptile](../greptile/index.md): hosted-only and rules-driven, the opposite answer to the same cost-control question.

## Bottom line

**Recommended for teams that want AI review on Bitbucket or Azure Repos, or anywhere, with their own model keys and no token markup.**
Not for teams that need a vendor with verified funding, an audited security program, or contractual longevity.
My disagreeable take: I trust a reviewer whose business model survives zero token markup more than one whose margin depends on it, because a SaaS that resells model usage is structurally tempted to skimp on tokens, and skimped tokens are exactly how reviewers quietly get worse.

## Changes

- 2026-08-30 - Created in the Code review category as the AGPL dual-license BYOK reviewer note.
- 2026-09-02 - Recorded the pricing restructure (Community free, Teams BYOK $10 per developer, Enterprise) and updated matrix pricing cells.
- 2026-09-05 - Added the Teams $8 per developer annual option alongside the $10 monthly rate.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-24 - Refreshed the repo numbers to 1,416 stars and 159 forks with a same-day push; tiers and prices unchanged.
- 2026-10-07 - Added the kodustech/kodus-ai star history chart to the Status section.
- 2026-10-07 - Recorded the vendor's new research surfaces (CodeReviewBench and the State of AI Code Review report) in Strengths and Cautions with the vendor-run caveat, and refreshed the repo to 1,452 stars pushed October 7.
- 2026-10-11 - Recorded the vendor's third research surface, the tools benchmark against CodeRabbit, GitHub Copilot, and Cursor (Kody first at 30 of 38 known issues), noted its self-favoring design and self-contradictory methodology text in Cautions, and refreshed repo counts.
- 2026-10-20 - Rotation re-verification: corrected forge breadth to five providers (the docs and homepage FAQ name Forgejo/Gitea alongside GitHub, GitLab, Bitbucket, and Azure Repos; the note said four), moved the push date to October 20 with no release after web-1.2.7, and re-fetched every cited URL live; prices, tiers, and benchmark figures unchanged.
- 2026-10-22 - Volatile re-verification: corrected the release record, the previous run's no-release-after-web-1.2.7 note was written before three routine releases published later that October 20 (2.2.7 backend fixes, web-1.2.8, mcp-manager-2.1.3), and the push date moved to October 22; prices and benchmark figures unchanged.
- 2026-10-25 - Volatile re-verification: the push moved to October 25 with no release after selfhosted-2.2.6, and the Kody Pilot Program discount banner (30 to 100 percent off for startups, open-source projects, and weaker-currency countries) joined the pricing page; tiers and list prices unchanged.
- 2026-10-26 - Volatile re-verification: the push moved to October 26 with no release after selfhosted-2.2.6; prices and benchmark figures unchanged.
- 2026-10-30 - Volatile re-verification: the push moved to October 30 and the October 29 release batch (2.2.9, web-1.2.10, selfhosted-2.2.7, mcp-manager-2.1.5) added conditional PR approval keyed on historical code-area risk, auto-paused noisy Kody rules, a new finding dedup, and an EE-license clarification of Community self-hosted production rights; prices unchanged on re-fetch.
- 2026-11-01 - Volatile re-verification: the push moved to October 31 with no release after selfhosted-2.2.7; prices and benchmark figures unchanged.
- 2026-11-05 - Volatile re-verification: recorded the November 2 bug-fix batch (2.2.10, web-1.2.11, selfhosted-2.2.8) and the November 3 batch (2.2.11, web-1.2.12, selfhosted-2.2.9, mcp-manager-2.1.6: a second OpenAI-compatible endpoint getting its own BYOK key, Kody Rules evaluating on Azure Repos, proactive MCP hints in tool _meta); the push moved to November 5; prices and benchmark figures unchanged.
- 2026-11-07 - Volatile re-verification: recorded 2.2.12 (November 5, a fix for GitHub App linking that logs the failing step and skips null installations) and the push moved to November 6; prices and benchmark figures unchanged.
- 2026-11-08 - Volatile re-verification: the push moved to November 8 while main's latest commit stays November 7, no release after 2.2.12; prices re-fetched unchanged and benchmark figures unchanged.
- 2026-11-11 - Volatile re-verification: recorded the November 9 release batch (2.2.13, web-1.2.13, selfhosted-2.2.10, cli-v0.4.22, mcp-manager-2.1.7: custom agents reporting their own failures with cited files, skills and docs read from the rules repository, sandbox capacity queuing with a circuit breaker, 2.2.10 hotfix security follow-ups, and CLI dashboard commands for token usage, cockpit metrics, and agent management behind auth login); the push and main's latest commit both moved to November 11; prices and benchmark figures unchanged.
- 2026-11-13 - Volatile re-verification: recorded 2.2.14 (November 12, a Forgejo webhook hotfix resolving webhooks on the instance that sent them); the push moved to November 13 with main's fix merge active November 12; prices and benchmark figures unchanged.
- 2026-11-15 - Volatile re-verification: the push moved to November 15 with main active November 14 and no release after 2.2.14; prices re-fetched unchanged and benchmark figures unchanged.
- 2026-11-18 - Volatile re-verification: recorded the November 17 batch (2.2.15, web-1.2.14, selfhosted-2.2.11: implementation-check status decisions keyed on what each suggestion asked for, undecided outcomes recorded, paired eval cases per model, Ubuntu 26.04 e2e support); the push and main's latest commit both moved to November 18; prices and benchmark figures unchanged.
- 2026-11-20 - Volatile re-verification: recorded the November 19 hotfix pair (2.2.16, a non-blocking Azure diff, a stall watchdog, and two catastrophic regexes; 2.2.17, worker freezes behind health-check kills stopped, the quadratic secret-file grep filter made linear, per-detector time bounds, a stall watchdog); the push and main's latest commit both moved to November 19; prices re-fetched unchanged and benchmark figures unchanged.
- 2026-11-22 - Volatile re-verification: the push and main's latest commit both moved to November 21 (a Kody Rules fix reading the PR description past its first 1,000 characters); no release after 2.2.17; prices and benchmark figures unchanged.
- 2026-11-24 - Volatile re-verification: recorded the November 22 batch (2.2.18, web-1.2.15, selfhosted-2.2.12, mcp-manager-2.1.8: a whole-repository deep scan with findings filed in Kody Issues, specialist agents on the pull-request timeline, CLI-configured PR risk routing and approval policies, monthly auto top-up limits, and GitLab webhooks resolved on the instance that sent them); the push moved to November 24 with main's latest commit November 23 (a day of code-review fixes on the glob prefilter, the list cache, and per-run token counts); prices re-fetched unchanged and benchmark figures unchanged; reworded a banned-term word out of the Bottom line, meaning unchanged.
- 2026-11-26 - Rotation re-verification plus volatile re-check: every cited URL re-fetched live and prices unchanged (Community free, Teams BYOK $10 monthly and $8 annual, Enterprise custom); no release after the November 22 batch, and main's unreleased batch merged November 25 makes the fixed sandbox outbound IP an opt-in organization setting on Teams and Enterprise and lifts Kody's change request once its critical findings are fixed; pushed_at moved to November 26 with main's latest commit November 25.
- 2026-11-29 - Volatile re-verification: no release after the November 22 batch; main's unreleased fix batch of November 28 (pull requests #2793 to #2805: review-sandbox hold fixes, per-minute LLM limit waits, BYOK reasoning and MiniMax fixes, self-hosted compose values, Forgejo @kody replies) recorded in Status; pushed_at moved to November 29 on side branches with main's latest commit November 28; prices re-fetched unchanged and benchmark figures unchanged.
- 2026-12-02 - Volatile re-verification: recorded the November 30 batch (2.2.19, web-1.2.16, selfhosted-2.2.13, mcp-manager-2.1.9: the prompt sized by the diffs actually sent, an answer-only-on-explicit-mention setting, an on-PR explanation when Kody skips an unlicensed author, the check concluded as skipped when the organization's API key is out of credits, line-less rule findings kept at PR level, and the CLI's --fail-on message moved to stderr); the November 25 and November 28 batches remain unreleased; pushed_at moved to December 2 with main's latest commit December 2 (the #2858 web dependencies merge); prices re-fetched unchanged (Community free, Teams BYOK $10 monthly and $8 annual, Enterprise custom); settled the pre-flight license finding by reading license.md (AGPL-3.0 outside the Enterprise Code, the Kodus Enterprise Code License under ee/ and .ee. files, NOASSERTION on GitHub) and citing it in References; benchmark re-read: CodeReviewBench now scores 121 confirmed bugs across the same 30 PRs in two review modes ranked by F2 (best Balanced recall 68.6 percent, Kimi K3.1 Pro, 27 models measured, against 95 bugs and 44.2 percent on the earlier fetches), and the tools benchmark is unchanged (Kody 30 of 38, Cursor 22, Copilot 20, CodeRabbit 15).
- 2026-12-04 - Volatile re-verification: no release after the November 30 batch; main's unreleased merges of December 2 and 3 recorded in Status (the #2870 workflow fix, the #2871 Git-connections QA pass, the #2841 CSV export, the #2883 test sharding); pushed_at moved to December 4 on side branches with main's latest commit December 3; prices re-fetched unchanged (Community free, Teams BYOK $10 monthly and $8 annual, Enterprise custom); benchmark re-read: CodeReviewBench now scores 236 confirmed bugs across the same 30 PRs with best Balanced recall 53.8 percent and best Heavy recall 58.9 percent (Kimi K3.1 Pro), a gold set grown again from the 121 bugs and 68.6 percent read on 2026-12-02, and the tools benchmark is unchanged (Kody 30 of 38, Cursor 22, Copilot 20, CodeRabbit 15).
- 2026-12-05 - Volatile re-verification: no release after the November 30 batch, 2.2.19 still the latest release; main's latest commit December 5 (the #2900 merge).

## See also

- [Code Review Feature Matrix](../code-review-feature-matrix/index.md) - where Kodus now sits among the category's members
- [CodeRabbit](../coderabbit/index.md) - the incumbent Kodus explicitly positions itself against
- [OpenCodeReview](../open-code-review/index.md) - the other open-source, bring-your-own-model reviewer
- [Rethinking Code Review in the Age of LLMs](../../../rethinking-code-review-in-the-age-of-llms/index.md) - what review is for when agents write the code
- [You Cannot Out-Review a Machine by Hand](../../../you-cannot-out-review-a-machine-by-hand/index.md) - why automated review exists at all

## References

- https://github.com/kodustech/kodus-ai - repo, 1,461 stars, 172 forks, AGPL-3.0 + EE dual license, pushed November 18, 2026 with main's latest commit the same day (GitHub API, as of 2026-10-11, push date re-checked 2026-10-20, 2026-10-22, 2026-10-24, 2026-10-25, 2026-10-26, 2026-10-30, 2026-10-31, 2026-11-05, 2026-11-07, 2026-11-08, 2026-11-11, 2026-11-13, 2026-11-15, and 2026-11-18, pushed November 18 with main active the same day; release ledger through November 17: 2.2.10, web-1.2.11, and selfhosted-2.2.8 on November 2 (routine fixes), 2.2.11, web-1.2.12, selfhosted-2.2.9, and mcp-manager-2.1.6 on November 3, 2.2.12 on November 5, a GitHub App-linking fix, the November 9 batch: 2.2.13, web-1.2.13, selfhosted-2.2.10, cli-v0.4.22, and mcp-manager-2.1.7, then 2.2.14 on November 12, a Forgejo webhook hotfix, and the November 17 batch: 2.2.15, web-1.2.14, and selfhosted-2.2.11, implementation-check status decisions and paired eval cases, still the latest release on 2026-11-18, pushed November 19 with main active the same day, 2.2.16 and 2.2.17 the November 19 hotfixes, still latest; re-queried 2026-11-22, pushed November 21 with main active the same day (a Kody Rules fix reading the PR description past its first 1,000 characters), no release after 2.2.17; re-queried 2026-11-24, pushed November 24 with main's latest commit November 23, the November 22 batch 2.2.18, web-1.2.15, selfhosted-2.2.12, and mcp-manager-2.1.8 the latest releases); re-queried 2026-11-26, pushed November 26 with main's latest commit November 25, no release after the November 22 batch; re-queried 2026-11-29, pushed November 29 on side branches with main's latest commit November 28 (the #2795 merge), no release after the November 22 batch; re-queried 2026-12-02, pushed December 2 with main's latest commit December 2 (the #2858 web dependencies merge), the November 30 batch 2.2.19, web-1.2.16, selfhosted-2.2.13, and mcp-manager-2.1.9 the latest releases; re-queried 2026-12-04, pushed December 4 on side branches with main's latest commit December 3 (the #2883 test-shard merge), the November 30 batch still the latest releases; re-queried 2026-12-05, pushed December 5 on side branches with main's latest commit December 5 (the #2900 merge), the November 30 batch still the latest releases
- https://raw.githubusercontent.com/kodustech/kodus-ai/HEAD/license.md - the root license text, read 2026-12-02: a dual-license model, AGPL-3.0 for the source outside the Enterprise Code, and the Kodus Enterprise Code License (license_ee.md) for files with `.ee.` in the name or under `ee/`, which lets self-hosted Community users run the unmodified Enterprise Code behind Community limits and forbids modifying it, bypassing the limits, offering it as a hosted or managed service, or selling it, with Enterprise use needing a license and local evaluation and contribution allowed, which GitHub reports as NOASSERTION <!-- preflight-license: unknown -->
- https://api.github.com/repos/kodustech/kodus-ai/releases/tags/2.2.19 - the November 30, 2026 batch release notes (the same change list under web-1.2.16 and selfhosted-2.2.13), fetched 2026-12-02 through the authenticated API, re-confirmed latest 2026-12-04
- https://kodus.io/ - product page and positioning; the supported-providers FAQ names GitHub, GitLab, Bitbucket, Azure DevOps, and Forgejo/Gitea, fetched 2026-10-20
- https://kodus.io/pricing/ - Community free, Teams BYOK $10/dev, Enterprise custom, no-markup FAQ, as of 2026-10-02, re-verified unchanged 2026-10-11, 2026-10-20, 2026-10-25, 2026-10-30, 2026-11-07, 2026-11-08, 2026-11-15, 2026-11-20, 2026-11-24, 2026-11-26, 2026-11-29, 2026-12-02, and 2026-12-04 (the Kody Pilot Program discount banner is new on the 2026-10-25 fetch)
- https://codereviewbench.com/ - the vendor-run model benchmark: 30 PRs, 95 golden bugs and best recall 44.2 percent on the earlier fetches, 121 confirmed bugs in two review modes (Balanced and Heavy) ranked by F2 with best Balanced recall 68.6 percent (Kimi K3.1 Pro, 27 models measured) on 2026-12-02, single-harness disclosure throughout, fetched 2026-10-07, re-verified 2026-10-11 and 2026-10-20, re-fetched 2026-12-02 (figures changed, the page now at www.codereviewbench.com) and 2026-12-04 (236 confirmed bugs across the same 30 PRs, best Balanced recall 53.8 percent and best Heavy recall 58.9 percent, both Kimi K3.1 Pro, the gold set grown again from 121)
- https://kodus.io/benchmark-ai-code-review/ - the vendor-run tools benchmark: Kody 30 of 38 known issues, Cursor 22, Copilot 20, CodeRabbit 15, per-run PRs public, methodology text internally inconsistent, fetched 2026-10-11, re-fetched unchanged 2026-10-20, 2026-12-02, and 2026-12-04
- https://kodus.io/data/ - the State of AI Code Review report: 180,739 suggestions, 71.8 percent of flagged PRs merged with a flag open, CC BY 4.0, fetched 2026-10-07, re-fetched unchanged 2026-10-20
- https://docs.kodus.io/ - documentation hub and self-host guide; the integration card names GitHub, GitLab, Bitbucket, Azure Repos, and Forgejo, re-fetched 2026-10-20
- https://docs.kodus.io/how_to_deploy/en/deploy_kodus/telemetry - self-hosted anonymous heartbeat and opt-out
- https://hn.algolia.com/api/v1/items/43572816 - Show HN launch, 3 points, April 3, 2025
- https://hn.algolia.com/api/v1/items/48049508 - Show HN, AGPLv3/BYOK, 4 points, May 7, 2026
- https://hn.algolia.com/api/v1/items/47248299 - Show HN for the Kodus CLI, 5 points, March 4, 2026
- https://hn.algolia.com/api/v1/items/46944149 - Show HN, "Open-Source Alternative to CodeRabbit", 1 point, February 9, 2026
