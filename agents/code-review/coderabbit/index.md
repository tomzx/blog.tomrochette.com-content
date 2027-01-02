---
title: CodeRabbit
created: 2026-08-30
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, llm=deepseek-v4.1-flash, code-review, ai-review, developer-tools]
readability: 3
audience_notes: >
  Engineers and engineering leads choosing an AI reviewer for pull requests.
  Assumes you know what a pull request is, what a GitHub App's repository permissions grant, and how per-seat SaaS pricing works.
---

CodeRabbit is a commercial AI code review service (the coderabbitai GitHub and GitLab app, plus CLI and IDE surfaces) that reviews every pull request automatically and is expanding into triage, change explanation, and security under the banner of Agentic Change Management.

## What it is

**It is the category's default install: the most-installed AI app on GitHub and GitLab, positioned as the independent verifier for code that agents write.**
CodeRabbit reviews every pull request automatically on GitHub and GitLab, flags issues with codebase-wide context and a per-team learning loop, and hands fixes to coding agents, with triage, change explanation, and security monitoring layered on top.
It runs on the pull request, in IDEs, in the terminal through a CLI, and behind a REST API.
It is proprietary SaaS from CodeRabbit, Inc., founded by Harjot Gill and Gur Singh, with self-hosting reserved for Enterprise and free reviews forever for public repositories.

## Status

**Active.**
The vendor changelog's newest entry is the Individual Developer plan, posted 2026-12-28.
Latest release: CLI v0.9.9, published 2026-12-09.

## Strengths

- **Distribution is real and compounding: 6M repositories under review and the top AI-assisted spot on GitHub Marketplace as of 2026-08-30.**
- One reviewer covers every surface code moves through (PR, IDE, CLI, agent handoffs), which is exactly what multi-agent teams need.
- The per-team Learnings loop and 40+ context sources target the false-positive noise that gets these tools turned off.
- Agent-skill security scanning is built in and on by default: SkillSpector runs sandboxed with LLM analysis disabled, a static pass that makes no LLM or network calls.
- Ranked #1 by online F1 in Martian's independent code review benchmark across nearly 300K PRs (vendor-reported, March 2026).
- The open source commitment is more than a free tier: $1.2M delivered on the first $1M pledge, and more than $10M committed on August 26, 2026.

## Cautions

- **In August 2025, Kudelski Security published an RCE exploit against CodeRabbit: a malicious .rubocop.yml in a PR executed attacker-controlled Ruby outside the sandbox on production servers, leaked API keys including the GitHub App private key, and could grant read and write access to 1M repositories including private ones.**
- The remediation is verified on both sides: Kudelski disclosed January 24, 2025, CodeRabbit disabled RuboCop within 1 hour, rotated credentials within 3, and shipped the sandboxing fix within 12, and Kudelski's writeup confirms the quick fix while noting other vendors it contacted never responded at all.
- The generalizable lesson: any PR-review SaaS holds write tokens across every repo you install it on, so one vendor bug is one bug across your whole portfolio.
- Critical market-share signal: Pullflow's analysis of 40.3M public PRs found GitHub Copilot overtook CodeRabbit as the top AI reviewer by PRs per month by November 2025, though CodeRabbit still led the cumulative 2025 count (632,256 vs 561,382 distinct PRs), and the metric measures participation, not review quality.
- Competitors position it as the verbose-but-cheaper option (Greptile's founder says switchers cite verbosity and concedes the price point), and the incident's "no customer data was accessed" claim is CodeRabbit's own, not independently verifiable.
- Metering creeps in at the edges: the pricing page's per-hour review allowances (5 on Essentials, 8 on Team, 10 on Advanced, fair-use capped, 12 on Enterprise) and the $0.25-per-reviewed-file rate stopped displaying by 2026-12-12, folded into the V2 model's per-review Carrots, the agent bills in credits at $1 each, varying by task (the $0.40 per agent minute the pricing page displayed on November 29 was gone on December 5, 2026), and running a library skill with `/skills` inside a task starts billed agent work (CLI v0.9.7, November 24, 2026).
- Scope keeps widening, and the newest surfaces carry shifting prices: Verify is free during its beta with test runs billed in Carrots after the trial (posted December 7, 2026), Deep Scan bills by variable pricing, and the agent credits sit outside the per-seat plans.

## Pricing

**Seat-based plans plus a usage-based V2 model that bills reviews in Carrots, as of 2026-12-12.**
The plans were renamed in late August 2026: Essentials is the new name for Pro and Team the new name for Pro Plus, at the same prices, Essentials $24 per user per month and Team $48 (both billed annually, $30 and $60 monthly, 14-day free trial), with Enterprise adding SSO, RBAC, API access, EU SaaS, and self-hosting at custom pricing.
The standalone $40 Security plan is gone: a new Advanced tier ($72 annual, $90 monthly) folds in continuous security monitoring and per-PR security review, and full codebase security scans outside it use variable pricing.
CodeRabbit Agent (the Slack agent) remains usage-billed, but the pricing page no longer shows its per-minute rate: on 2026-12-05 it reads each credit is $1, with credits used varying by task and a link to estimated credits per task (the billing docs: one Agent credit is $1 USD of usage, the credits a task uses depend on the work it takes, and a switch from Agent minutes to Agent credits that can show both on one invoice), where on 2026-11-29 it displayed $0.40 per agent minute (itself down from $0.50 in early September); usage-based reviews still bill $0.25 per reviewed file beyond included limits (the rate the pricing page displayed through 2026-12-05; by 2026-12-12 the page no longer displays it or the per-hour review allowances, both folded into the V2 model's per-review Carrots).
Agent usage can also be planned in Carrots since November 28, 2026, an estimating unit where one Carrot represents $1 USD; it changes no price, since existing credits keep their dollar value, and since December 7 the same unit is the V2 model's actual billing currency.
The V2 Review Harness (changelog entry of December 7, 2026) moves billing from seats to usage: each review costs Carrots (1 Carrot = $1), with Essentials at 1 Carrot per review and Advanced at 3, the Team plan merged into Essentials in the V2 lineup (Essentials, Advanced, Enterprise), usage beyond the shared balance billed at $1 per Carrot with no rollover, and Verify test runs free during the trial then billed in Carrots; admins upgrade from Billing and new organizations land on V2 during their 14-day Advanced trial, while V1 seat-based subscriptions keep their plans, prices, and billing cycles unchanged for as long as the team wants.
The changelog entry of December 17, 2026 adds base review price caps: on standard usage-based plans the base charge per review tops out at 5 Carrots on Essentials and 10 on Advanced and Enterprise.
The Individual Developer plan (December 28, 2026) covers one developer on a personal GitHub account: it starts on Essentials with 50 Carrot credits ($50) included each month and no trial, Reviews, Verify, Deep Scan, and Coding Agent all drawing from that balance, and the pricing page's banner reads that individual developers get 50 free credits ($50) every month.
Public repositories get reviews free forever, no setup required.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-08 | Essentials, Team | Plans renamed from Pro and Pro Plus at unchanged prices: Essentials $24/user/mo, Team $48 (annual; $30 and $60 monthly). | [coderabbit.ai/pricing](https://www.coderabbit.ai/pricing) |
| 2026-08 | Advanced | New Advanced tier ($72 annual, $90 monthly) replaced the standalone $40 Security plan. | [coderabbit.ai/pricing](https://www.coderabbit.ai/pricing) |
| 2026-09 | Slack agent | Usage price cut from $0.50 to $0.40 per agent minute. | [coderabbit.ai/pricing](https://www.coderabbit.ai/pricing) |
| 2026-12 | CodeRabbit Agent | The pricing page stopped showing the $0.40 per agent minute rate (still displayed 2026-11-29) and prices Agent usage in credits at $1 each, varying by task; no per-minute rate stated on the page as of 2026-12-05, and the billing docs describe a switch from Agent minutes to Agent credits. | [coderabbit.ai/pricing](https://www.coderabbit.ai/pricing), [billing docs](https://docs.coderabbit.ai/code/access-and-billing) |
| 2026-12-07 | V2 Review Harness plans | Usage-based model introduced: each review billed in Carrots (1 Carrot = $1, Essentials 1 per review, Advanced 3), Team merged into Essentials in the V2 lineup, usage beyond the shared balance at $1 per Carrot with no rollover; V1 seat-based plans unchanged. | [the announcement post](https://www.coderabbit.ai/blog/v2-review-harness-usage-based-pricing-model) |
| 2026-12-28 | Individual Developer | New plan: one developer on a personal GitHub account, starting on Essentials with 50 Carrot credits ($50) included each month and no trial; seat prices and the V2 Carrot terms unchanged. | [docs.coderabbit.ai/changelog](https://docs.coderabbit.ai/changelog), [coderabbit.ai/pricing](https://www.coderabbit.ai/pricing) |

## Compared to

- [Greptile](../greptile/index.md): the review-only rival betting on learned rules and self-hosting in your own VPC; its founder concedes CodeRabbit is cheaper, Greptile's pitch is fewer and sharper comments.
- [OpenCodeReview](../open-code-review/index.md): Alibaba's Apache-2.0 CLI with bring-your-own model keys; choose it when code cannot leave your infrastructure, CodeRabbit when you want turnkey.
- GitHub Copilot code review: platform-native and, per Pullflow, now ahead on monthly PR volume; choose CodeRabbit for cross-repo context, learning loops, and GitLab coverage, Copilot if you are all-in on GitHub and want one fewer vendor.

## Bottom line

**Recommended for teams flooded with agent-generated PRs that want one reviewer covering PR, IDE, and CLI across GitHub and GitLab.**
Not for teams whose threat model rules out a third party holding write tokens across all their repositories, or that need self-hosting below the Enterprise tier.
My disagreeable take: the exploit history makes CodeRabbit more credible, not less, because surviving a public RCE with remediation measured in hours is better operational evidence than any benchmark win, and I would still rather pay this bill than pay the false-negative cost of a human-only queue at agent PR volumes.

## Changes

- 2026-08-30 - Created in the owner-requested Code review category seed, recording the funding ladder, the Kudelski exploit record, and the Pullflow market analysis.
- 2026-09-02 - Pricing restructured: Essentials and Team renames, plus a new Advanced tier replacing the $40 Security plan.
- 2026-09-04 - Slack agent price cut from $0.50 to $0.40 per agent minute.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-10-01 - Reworded banned-term words out of the prose; meaning unchanged.
- 2026-10-16 - Rotation re-verification: added the Engineer on-demand product (Slack-driven coding tasks and automations) to the surface inventory; every cited URL re-fetched live, all prices unchanged.
- 2026-10-24 - Rotation re-verification: every cited URL re-fetched live, all prices unchanged (Essentials $24, Team $48, Advanced $72 annual, $0.40 agent minute), homepage claims (17K customers, 6M repositories) still displayed; added the Grok Build Plugin Marketplace and Cursor Origin marketplace distributions from the vendor's October 21 to 22 posts.
- 2026-10-31 - Rotation re-verification: every cited URL re-fetched live; prices unchanged (Essentials $24, Team $48, Advanced $72 annual, $0.40 agent minute) and the homepage claims (17K customers, 6M repositories) still displayed; no factual drift.
- 2026-11-05 - Pointed the See-also matrix link at the Code Review Feature Matrix; its line described the category matrix this note joins but linked the evaluation-review one.
- 2026-11-11 - Rotation re-verification: every cited URL re-fetched live (the Pullflow report now resolves through a www redirect with the analysis intact); all prices unchanged (Essentials $24, Team $48, Advanced $72 annual, $0.40 agent minute, $0.25 per reviewed file) and the homepage claims (17K customers, 6M repositories) still displayed; no factual drift.
- 2026-11-18 - Rotation re-verification: every cited URL re-fetched live, all prices unchanged (Essentials $24, Team $48, Advanced $72 annual, $0.40 agent minute, $0.25 per reviewed file), and the homepage scale claims moved from 17K customers and 6M repositories to 20K and 8.5M; the funding, exploit, benchmark, and market-share facts all stood unchanged.
- 2026-11-24 - Rotation re-verification: every cited URL re-fetched live, all prices unchanged (Essentials $24, Team $48, Advanced $72 annual, $0.40 agent minute, $0.25 per reviewed file) and the homepage claims still 20K customers and 8.5M repositories; corrected the Cursor Origin post's date from October 21 to October 13, 2026, its published date on the live page, and the on-demand product naming, the pricing page listing CodeRabbit Agent and Deep Scan where the note said Engineer; recorded the November launches from the vendor changelog in What it is (the API and hosted MCP server, the configuration directory, Automatic Approvals with a minimum blocking severity, the JetBrains plugin beta, and CodeRabbit Verify) and added a scope caution.
- 2026-11-26 - Full re-verification on a cross-category handoff: every cited URL re-fetched live, all prices unchanged (Essentials $24, Team $48, Advanced $72 annual, $0.40 agent minute, $0.25 per reviewed file) and the homepage claims still 20K customers and 8.5M repositories; recorded SkillSpector (changelog entry of June 11, 2026: reviews run Nvidia's scanner on changed agent-skill and MCP configuration files by default, opt-out `reviews.tools.skillspector.enabled: false`, its tool guide at docs.coderabbit.ai/tools/skillspector fetched while www.coderabbit.ai/tools/skillspector answers 404) in What it is and Strengths, and the changelog entries of November 20 to 24 (Deep Scan Focus mode, Configuration V3, Learnings as documentation PRs, and `coderabbit verify` in CLI v0.9.7).
- 2026-11-29 - Re-verification on a coordinator handoff: every cited URL re-fetched live, all prices unchanged (Essentials $24, Team $48, Advanced $72 annual, $0.40 agent minute, $0.25 per reviewed file) and the homepage claims still 20K customers and 8.5M repositories; the changelog citation confirmed at docs.coderabbit.ai/changelog (www.coderabbit.ai/changelog redirects there); recorded in What it is, Cautions, and Pricing the CLI v0.9.7 removal of the skill-library commands (`code skills list` and `code skills run` removed, library skills running with `/skills` inside a task, which starts billed agent work, changelog entry of November 24, 2026) and the Carrot usage estimates for CodeRabbit Agent (November 28, 2026, one Carrot representing $1 USD, existing credits keeping their dollar value, the guide enabling no paid usage).
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched live, the plan prices unchanged (Essentials $24, Team $48, Advanced $72 annual, $0.25 per reviewed file), the homepage claims still 20K customers and 8.5M repositories, and the review-velocity allowances still 5, 8, 10, and 12; the pricing page no longer displays the $0.40 per agent minute rate it showed on 2026-11-29 and prices CodeRabbit Agent in credits at $1 each varying by task (the billing docs describing a switch from Agent minutes to Agent credits), recorded in Cautions and Pricing with a Price history row; recorded the changelog entries of November 24, 2026 (security findings filed as Jira or Linear tickets, one finding or a whole scan by severity, with new findings from later scans filed until automatic tickets are turned off) and November 30, 2026 (formal verification: a small model of a finding's logic run through TLA+, SMT, Lean, or Quint, View evidence on GitHub, the checks on every Cloud plan by default and never deciding a finding alone) in What it is.
- 2026-12-12 - Rotation re-verification: recorded the V2 Review Harness pricing model (changelog entry and announcement post of December 7, 2026): billing moves from seats to Carrots (1 Carrot = $1, Essentials 1 Carrot per review, Advanced 3, Team merged into Essentials in the V2 lineup, usage beyond the shared balance at $1 per Carrot with no rollover, Verify test runs billed in Carrots after the trial), with V1 seat-based plans unchanged, in What it is, Cautions, and Pricing with a Price history row; recorded CLI v0.9.8 (December 3, settings and review-instruction exports through `coderabbit api repositories`) and CLI v0.9.9 (December 9, post-quantum download signature verification, local reviews of unpushed comparison commits, `--base-commit` without a base branch); the pricing page no longer displays the $0.25-per-reviewed-file rate or the per-hour review allowances (both folded into the V2 model), and the homepage claims still 20K customers and 8.5M repositories; every cited URL re-fetched live.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched live, all prices unchanged (Essentials $24, Team $48, Advanced $72 annual, the V2 model billing reviews in Carrots at 1 = $1 with Essentials at 1 per review and Advanced at 3) and the homepage claims still 20K customers and 8.5M repositories; recorded the changelog entries of December 14 to 18, 2026 (Verify setup as code, the Azure DevOps approval recheck, the coding agent setup guides, the base review price caps topping the base charge per review out at 5 Carrots on Essentials and 10 on Advanced and Enterprise, and the review budget guide) in What it is and Pricing.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched live, all prices unchanged (Essentials $24, Team $48, Advanced $72 annual, the V2 Carrot terms) and the homepage claims still 20K customers and 8.5M repositories; the changelog's newest entry is still the review budget guide of December 18, 2026; no factual drift.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched live, all prices unchanged (Essentials $24, Team $48, Advanced $72 annual, the V2 Carrot terms, the $0.25-per-reviewed-file rate and per-hour allowances still not displayed) and the homepage claims still 20K customers and 8.5M repositories; the changelog's newest entry is still the review budget guide of December 18, 2026; no factual drift.
- 2027-01-01 - Rotation re-verification: every cited URL re-fetched live, all prices unchanged (Essentials $24, Team $48, Advanced $72 annual, the V2 Carrot terms) and the homepage claims still 20K customers and 8.5M repositories; recorded the Individual Developer plan (changelog entry and pricing page of December 28, 2026: one developer on a personal GitHub account, starting on Essentials with 50 Carrot credits ($50) included each month and no trial, Reviews, Verify, Deep Scan, and Coding Agent drawing from the same balance) in What it is and Pricing with a Price history row.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the changelog feature history, the surface inventories, and the setup and config-key details; the formal-verification reference grounding only that removed paragraph went with it, and the other facts and references are unchanged.

## See also

- [Greptile](../greptile/index.md) - the closest hosted rival and its learned-rules counter-bet
- [OpenCodeReview](../open-code-review/index.md) - the self-hosted, license-zero end of the same category
- [Code Review Feature Matrix](../code-review-feature-matrix/index.md) - the category matrix this note joins
- [Rethinking Code Review in the Age of LLMs](../../../rethinking-code-review-in-the-age-of-llms/index.md) - the corpus essay on what review means when agents write the code
- [You Cannot Out-Review a Machine by Hand](../../../you-cannot-out-review-a-machine-by-hand/index.md) - why the review queue needed automation in the first place

## References

- https://www.coderabbit.ai/ - the product surface: review surfaces and integrations, and the distribution claims quoted in Strengths (6M repositories under review, the top AI-assisted Marketplace spot as of 2026-08-30)
- https://www.coderabbit.ai/pricing - the plan prices and V2 usage terms as of 2027-01-01: Essentials $24, Team $48, Advanced $72 per user per month annual, reviews billed in Carrots (1 Carrot = $1, Essentials 1 per review, Advanced 3), and the Individual Developer plan at 50 Carrot credits monthly
- https://www.coderabbit.ai/blog/v2-review-harness-usage-based-pricing-model - the V2 review harness and usage-based pricing announcement: a shared Carrot balance across the platform instead of paid seats for occasional contributors, the V2 plans (Essentials, Advanced, Enterprise), and Verify billed in Carrots after the trial
- https://www.coderabbit.ai/blog/introducing-agentic-change-management - the Triage, Change Stack, and Security launch announcement of August 12, 2026
- https://www.coderabbit.ai/blog/coderabbit-cli-free-ai-code-reviews-in-your-cli - the CLI launch, September 16, 2025
- https://www.coderabbit.ai/blog/coderabbit-expands-its-commitment-to-open-source - the $10M+ open source commitment of August 26, 2026, grounding the Strengths line
- https://www.coderabbit.ai/blog/our-response-to-the-january-2025-kudelski-security-vulnerability-disclosure-action-and-continuous-improvement - the vendor's remediation timeline for the exploit
- https://kudelskisecurity.com/research/how-we-exploited-coderabbit-from-a-simple-pr-to-rce-and-write-access-on-1m-repositories - the Kudelski Security writeup, August 19, 2025
- https://pullflow.com/state-of-ai-code-review-2025 - the critical 40.3M-PR market-share analysis grounding the Copilot-overtake caution
- https://hn.algolia.com/api/v1/items/44953032 - the exploit thread on Hacker News, 687 points and 227 comments, posted August 19, 2025
- https://hn.algolia.com/api/v1/items/42451968 - the Greptile thread where its founder positions CodeRabbit as verbose but cheaper
- https://www.coderabbit.ai/blog/coderabbit-spacex-super-intelligence-partner-network - the Grok Build Plugin Marketplace listing via the SpaceX Super Intelligence Partner Network, October 22, 2026
- https://www.coderabbit.ai/blog/coderabbit-independent-validation-cursor-origin - the Cursor Origin app-marketplace launch-partner post, October 13, 2026
- https://docs.coderabbit.ai/changelog - the vendor changelog: the November 2026 launches (the API and hosted MCP server, the configuration directory, Automatic Approvals, the JetBrains beta, CodeRabbit Verify), SkillSpector, CLI v0.9.7 through v0.9.9, the V2 Review Harness, the base review price caps, and the Individual Developer plan of December 28, 2026
- https://docs.coderabbit.ai/tools/skillspector - the SkillSpector tool guide: the six file names it runs on, on by default, the `reviews.tools.skillspector.enabled` key and the Reviews → Tools toggle, sandboxed static analysis with LLM analysis disabled
- https://docs.coderabbit.ai/code/access-and-billing - the Agent billing docs: one Agent credit is $1 USD of usage, the credits a task uses depend on the work it takes, and the switch from Agent minutes to Agent credits
