---
title: Kodus
created: 2026-08-30
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, llm=deepseek-v4.1-flash, code-review, ai-review, open-source, developer-tools]
readability: 3
audience_notes: >
  Engineers and engineering leads evaluating self-hostable or open-source AI reviewers,
  comfortable reading a dual license and comparing a BYOK platform fee against per-seat SaaS.
---

Kodus is an open-source AI code reviewer named Kody (AGPL-3.0 plus a commercial enterprise-edition dual license) that reviews pull requests on GitHub, GitLab, Bitbucket, Azure Repos, and Forgejo/Gitea, self-hosted or via Kodus Cloud, with whatever model you bring.

## What it is

**The pitch is control: your model, your keys, your costs, with zero markup on tokens.**
Kody, its reviewer agent, learns your team's workflow and reviews pull requests for quality, security, and performance, with custom rules written in plain language.
It posts PR comments on GitHub, GitLab, Bitbucket, Azure Repos, and Forgejo/Gitea, runs from a CLI locally or in CI, or comes hosted as Kodus Cloud for teams that do not want to operate it.
It is open source under AGPL-3.0 with a commercial enterprise edition, from the Kodus team.

## Status

**Active.**
Pushed 2026-12-30, with main's latest commit the Anthropic automatic-caching fix of the same day (GitHub API, as of 2026-12-31).
Pull requests are still merging, the newest in the 2026-12-30 batch (#3257 and #3259).
Latest release: 2.2.33 with selfhosted-2.2.19, published 2026-12-30.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=kodustech/kodus-ai&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=kodustech/kodus-ai&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=kodustech/kodus-ai&type=date&legend=top-left" />
</picture>

## Strengths

- **Model-agnostic BYOK with a published zero-markup price calculator, which no incumbent in this category offers.**
- Forge breadth matches the category's widest: GitHub, GitLab, Bitbucket, Azure Repos, and Forgejo/Gitea, the same five-provider spread PR-Agent covers.
- Real self-hosting, with a deploy guide and a documented one-heartbeat-per-day anonymous telemetry opt-out.
- **The vendor now publishes measurements instead of only claims: CodeReviewBench scores models on actual PR diffs (30 PRs, 245 confirmed bugs as of 2026-12-17, best Balanced-mode recall 58.8 percent and best Heavy recall 66.5 percent, both by GPT-6.3 Astra, the gold set grown again from the 238 read on 2026-12-11, every scorecard versioned in a repo), the State of AI Code Review report analyzes 180,739 production suggestions (71.8 percent of flagged PRs merge with a flag open), and a tools benchmark runs Kody against CodeRabbit, GitHub Copilot, and Cursor on the same 38 known-issue PRs with Kody first at 30 of 38 and every run's PR public, all under a stated vendor-run disclosure.**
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
- 2026-12-08 - Rotation re-verification plus volatile re-check: no release after the November 30 batch, 2.2.19 still the latest release; main's unreleased merges of December 5 to 7 recorded in Status (the standing-verdict business-logic fixes, the #2896 human-approval signal, the #2911 and #2919 deep-scan changes, the #2918 multi-connection fix, and the #2924 Repositories settings redesign), pushed_at December 7 with main's latest commit the #2924 merge; prices re-fetched unchanged (Community free, Teams BYOK $10 monthly and $8 annual, Enterprise custom); benchmark re-read unchanged (236 confirmed bugs across 30 PRs); every cited URL answered 200.
- 2026-12-09 - Volatile re-check plus the non-volatile page re-read owed from the 2026-12-08 gap: pushed_at December 9 with main's latest commit the #2939 merge (capping huge tool-result token counts), the November 30 batch still the latest release; the product page, docs hub, telemetry page, pricing page (Community free, Teams BYOK $10 monthly and $8 annual, Enterprise custom, the Pilot Program banner standing), CodeReviewBench (the 236-bug gold set), the tools benchmark (38 known issues, the nine-selected-PR wording), and the report (180,739 suggestions, 71.8 percent) re-read with their claims standing.
- 2026-12-10 - Volatile re-verification: recorded the December 9 release batch (2.2.20, web-1.2.17, selfhosted-2.2.14, mcp-manager-2.1.10: several Git connections in one workspace, GitHub issue artifacts read into the task context, business-logic validation beside the review on the pull-request page, kody-rules shard siblings reusing their leader's prompt cache, and queue consumer-failure retries without the delayed-message plugin); the push and main's latest commit both moved to December 10 (the #2959 merge), the batch now the latest releases.
- 2026-12-11 - Rotation re-verification plus volatile re-check: recorded the CodeReviewBench gold set growth from 236 to 238 confirmed bugs with the best recalls re-cut (Balanced 53.4 percent, Heavy 58.4 percent, both Kimi K3.1 Pro); the push and main's latest commit both moved to December 11 (the #3004 protobufjs merge, the spec-link fixes, and the Dependabot removal restoring the CI workflows); prices re-fetched unchanged (Community free, Teams BYOK $10 monthly and $8 annual, Enterprise custom) with the Pilot Program banner standing; every cited URL re-fetched live.
- 2026-12-13 - Volatile re-verification: the push moved to December 13 with main's latest commit December 12 (the #3031 re-check rationale fixes, the #3029 GitLab line-range fix, and the #3024 runtime-QA stress-findings merges); no release after the December 9 batch, 2.2.20 still the latest releases; prices re-fetched unchanged (Community free, Teams BYOK $10 monthly and $8 annual, Enterprise custom).
- 2026-12-14 - Volatile re-verification: the push moved to December 14 with main's latest commit December 13 (the #3032 approval-surfaces merge, an unknown approval status no longer recording a hold); no release after the December 9 batch, selfhosted-2.2.14 still the latest selfhosted tag.
- 2026-12-15 - Volatile re-verification: recorded cli-v0.4.23 (December 15) as the latest release, shipping Kody Runtime with the intent oracle (#2641) on every Git platform with source egress cut (#2965), opt-in self-hosted ALPHA_FEATURES gates (#2958), hub-mediated source fetches for PAT-connected organizations (#2962), and whole-token redaction of GitHub stateless installation tokens (#2968); the push and main's latest commit moved to December 15 (the #3061 e2e merge); prices re-fetched unchanged (Community free, Teams BYOK $10 monthly and $8 annual, Enterprise custom).
- 2026-12-16 - Volatile re-verification: the December 15 batch completed (2.2.21, web-1.2.18, selfhosted-2.2.15 GitHub's latest, mcp-manager-2.1.11 beside the recorded cli-v0.4.23), 2.2.21 adding the Langfuse v4 root observations (#2967), SHA-256 repository checkouts (#2972), approval decisions explained on the pull-request page (#2973), and the database-load webhook monitor (#2975); the push moved to December 16 with main's latest commit the December 15 #3081 merge (Kody Proof configuration, E2E triggers, and retries).
- 2026-12-17 - Rotation re-verification plus volatile re-check: recorded the December 16 batch (2.2.22, web-1.2.19, and hotfix 2.2.23, now GitHub's latest release: Runtime images and cell base built from CI, Proof quarantine scoped to known test failures, label and team approval policies saved on connected repositories, grouped cockpit timeline markers with a cockpit suggestions command, a self-hosted Deep Scan alpha setup guide, and the Repositories page loading without Git members to cut review latency, 2.2.23 fixing the Runtime environments screen's empty repository list for organizations with a removed team) and the push and main's latest commit moving to December 17 (the #3111 support fix merge); benchmark re-read: CodeReviewBench now scores 245 confirmed bugs across the same 30 PRs with best Balanced recall 58.8 percent and best Heavy recall 66.5 percent, both GPT-6.3 Astra (the gold set grown again from the 238 read on 2026-12-11); prices re-fetched unchanged (Community free, Teams BYOK $10 monthly and $8 annual, Enterprise custom) with the Pilot Program banner standing; every cited URL re-fetched live, the four GitHub-API URLs 403-throttled in the batch and re-fetched through the authenticated API.
- 2026-12-18 - Rotation re-verification plus volatile re-check: recorded the December 17 to 18 release batch (2.2.24 and its web pair web-1.2.20, now GitHub's latest release: the Runtime machine-size card, the out-of-memory blocker with the next size one click away, and the environment page's template-build-failure display, then 2.2.25's plan-checked risk preview and Proof Git-submodule support) and the push and main's latest commit moving to December 18 (the #3117 webhook-race fix merge); the Status lead sentence's push date refreshed from its stale December 7 snapshot; benchmark re-read: the 245-bug gold set standing (best Balanced recall still 58.8 percent, GPT-6.3 Astra); prices re-fetched unchanged (Community free, Teams BYOK $10 monthly and $8 annual, Enterprise custom) with the Pilot Program banner standing; every cited URL re-fetched live.
- 2026-12-19 - Volatile re-verification: recorded the December 18 evening batch (2.2.26 with its web pair web-1.2.21, now GitHub's latest release: plainer Proof verdicts with inconclusive outcomes named, the Run page's wait reasons and planned-check counts, service-boot file warnings, the refused-login test-account request, the separated failed image bake with its own retry, and the suite batching and tuning suggestions) and the push moving to December 19 with main's latest commit December 18 (the #3139 refused-PR display and in-place git credential update); prices re-fetched unchanged (Community free, Teams BYOK $10 monthly and $8 annual, Enterprise custom).
- 2026-12-20 - Volatile re-verification: recorded the December 19 batch (the 2.2.27 Runtime hotfix and web-1.2.22, several environments per repository each covering its scoped pull requests with out-of-scope ones saying so before setup, and pull request #3122 restoring Kody's approval when the host drops it on an unchanged diff); the push moved to December 20 with main's latest commit December 19; prices re-fetched on the visible page unchanged (Community free, BYOK Teams $10 per developer per month plus AI usage, with the annual rate sitting behind the page's monthly-annual toggle, Enterprise custom).
- 2026-12-22 - Volatile re-verification: recorded the December 21 batch (2.2.28, now GitHub's latest release: test-account probe sign-ins inside the cell with the account masked, withheld roles whose sign-in fails, the further-reaching planner naming declined causes, the bounded import graph, suites without complete coverage maps skipping full baselines, and the disk-margin cell fixes) and the push and main's latest commit moving to December 22 (the #3189 kody-rules fix); prices re-fetched unchanged (Community free, Teams BYOK $10 per developer per month, Enterprise custom).
- 2026-12-23 - Volatile re-verification: the push moved to December 23 with main's latest commit December 22 (the runtime setup-answer-spec test, after the #3189 kody-rules fix); no release after 2.2.28; prices re-fetched unchanged (Community free, Teams BYOK $10 per developer per month, Enterprise custom).
- 2026-12-25 - Volatile re-verification: recorded 2.2.29 (December 23) and 2.2.30 (December 24, now GitHub's latest release) beside track releases web-1.2.24, selfhosted-2.2.16, and mcp-manager-2.1.12 (December 23); the push and main's latest commit both moved to December 24 (the #3211 heavy-specialist-lens warning merge, after the GitLab removed-lines fix and the runtime captured-values fix); prices re-fetched unchanged (Community free, Teams BYOK $10 per developer per month, Enterprise custom).
- 2026-12-26 - Volatile re-verification: the push moved to December 26 with main's latest commit December 25 (the live-planner review settlements, the ninth through fourteenth fixes); 2.2.30's GitHub publication is now stamped December 26, with new web-1.2.25 and mcp-manager-2.1.13 releases published in the same minutes; prices re-fetched unchanged (Community free, Teams BYOK $10 per developer per month, Enterprise custom).
- 2026-12-27 - Volatile re-verification: recorded selfhosted-2.2.17 (published December 26, minutes after the batch) completing the December 26 release set, now GitHub's latest release; the push and main's latest commit both moved to December 27 (the Bedrock fix routing profile-only models to the global inference profile); prices re-fetched unchanged (Community free, Teams BYOK $10 per developer per month, Enterprise custom).
- 2026-12-28 - Volatile re-verification: the push moved to December 28 with main's latest commit December 27 (the #3222 runtime task-cap fix); no release after selfhosted-2.2.17; prices re-fetched unchanged (Community free, Teams BYOK $10 per developer per month, Enterprise custom).
- 2026-12-29 - Volatile re-verification: the push moved to December 29 with main's latest commit the December 28 #3231 merge (the browser-probe sign-in fix for an app calling its API on another port), beside the #3223 secret-store-start and #3228 capture-path fixes; no release has followed selfhosted-2.2.17.
- 2026-12-30 - Volatile re-verification: recorded 2.2.31 and 2.2.32 (both published December 29, 2.2.32 now GitHub's latest release: the merged Bedrock routing, org-token-budget, and Proof-Run fixes, then the prod Runtime images built on a native arm64 runner); the push and main's latest commit moved to December 30 (the Anthropic automatic-caching fix for agent loops).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the provider and model enumerations and the docs citations; the facts and the references that still ground claims are unchanged.

## See also

- [Code Review Feature Matrix](../code-review-feature-matrix/index.md) - where Kodus now sits among the category's members
- [CodeRabbit](../coderabbit/index.md) - the incumbent Kodus explicitly positions itself against
- [OpenCodeReview](../open-code-review/index.md) - the other open-source, bring-your-own-model reviewer
- [Rethinking Code Review in the Age of LLMs](../../../rethinking-code-review-in-the-age-of-llms/index.md) - what review is for when agents write the code
- [You Cannot Out-Review a Machine by Hand](../../../you-cannot-out-review-a-machine-by-hand/index.md) - why automated review exists at all

## References

- https://github.com/kodustech/kodus-ai - repo: AGPL-3.0 plus EE dual license, pushed 2026-12-30 with main's latest commit the Anthropic automatic-caching fix, 2.2.33 and selfhosted-2.2.19 published 2026-12-30 (GitHub API, as of 2026-12-31)
- https://raw.githubusercontent.com/kodustech/kodus-ai/HEAD/license.md - the root license text: a dual-license model, AGPL-3.0 for the source outside the Enterprise Code, and the Kodus Enterprise Code License (license_ee.md) for files with `.ee.` in the name or under `ee/`, which lets self-hosted Community users run the unmodified Enterprise Code behind Community limits and forbids modifying it, bypassing the limits, offering it as a hosted or managed service, or selling it, with Enterprise use needing a license and local evaluation and contribution allowed, which GitHub reports as NOASSERTION <!-- preflight-license: unknown -->
- https://kodus.io/ - product page and positioning; the supported-providers FAQ names GitHub, GitLab, Bitbucket, Azure DevOps, and Forgejo/Gitea
- https://kodus.io/pricing/ - Community free, Teams BYOK $10 per developer monthly ($8 annual), Enterprise custom, the no-markup FAQ, and the Kody Pilot Program discount banner, as of 2026-12-28
- https://codereviewbench.com/ - the vendor-run model benchmark: 30 PRs, 245 confirmed bugs as of 2026-12-17, best Balanced recall 58.8 percent and best Heavy recall 66.5 percent, both GPT-6.3 Astra, single-harness disclosure throughout
- https://kodus.io/benchmark-ai-code-review/ - the vendor-run tools benchmark: Kody 30 of 38 known issues, Cursor 22, Copilot 20, CodeRabbit 15, per-run PRs public, methodology text internally inconsistent
- https://kodus.io/data/ - the State of AI Code Review report: 180,739 suggestions, 71.8 percent of flagged PRs merged with a flag open, CC BY 4.0
- https://docs.kodus.io/ - documentation hub and self-host guide; the integration card names GitHub, GitLab, Bitbucket, Azure Repos, and Forgejo
- https://docs.kodus.io/how_to_deploy/en/deploy_kodus/telemetry - self-hosted anonymous heartbeat and opt-out
- https://hn.algolia.com/api/v1/items/43572816 - Show HN launch, 3 points, April 3, 2025, one of the thin-footprint signals behind the Cautions line
- https://hn.algolia.com/api/v1/items/48049508 - Show HN, AGPLv3/BYOK, 4 points, May 7, 2026, one of the thin-footprint signals
- https://hn.algolia.com/api/v1/items/47248299 - Show HN for the Kodus CLI, 5 points, March 4, 2026, one of the thin-footprint signals
- https://hn.algolia.com/api/v1/items/46944149 - Show HN, "Open-Source Alternative to CodeRabbit", 1 point, February 9, 2026, one of the thin-footprint signals
