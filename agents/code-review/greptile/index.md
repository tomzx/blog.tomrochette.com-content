---
title: Greptile
created: 2026-08-24
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, llm=deepseek-v4.1-flash, code-review, code-retrieval, developer-tools]
readability: 3
audience_notes: >
  Engineers evaluating an AI code reviewer with full-codebase context, or a codebase-understanding API.
  Assumes familiarity with PR review workflows and with what graph indexes do and do not solve.

---

Greptile is an AI code review service that indexes your repositories into a graph (files, functions, dependencies) and runs a swarm of review agents over every pull request.

**Greptile's durable asset is not its graph index, which is becoming commodity, but the standards it learns from your team's own review comments, a corpus no competitor can copy overnight.**

## What it is

**It is a validation layer, deliberately not a code generator.**
The product indexes repos, then parallel agents review PRs for bugs, security issues, and multi-file logic errors, learning each team's conventions by reading GitHub/GitLab comments (learnings isolated per organization).
TREX (beta) extends review with sandboxed execution, writing and running tests per PR.
Integrations point both ways: one-click handoff of each finding to Claude Code, Cursor, Codex, or Devin, a Greptile MCP server so agents can pull learned rules and resolve comments, a Claude Code plugin that reads and resolves Greptile comments on its own, /greploop, which lets any coding agent iterate with Greptile until its issues resolve, a CLI, auto-detection of CLAUDE.md and .cursorrules, and Jira/Notion context.
Self-hosted in your own AWS or air-gapped VPC is supported, with SOC 2 and forge coverage spanning GitHub, GitLab, Bitbucket Data Center, Gitea, and Perforce P4 per the pricing page as of 2026-11-01, plus a bulk API for building your own tools on the index.
Behind it is Tabnam, Inc., a YC W24 company founded in 2023 by three Georgia Tech graduates (Daksh Gupta, Soohoon Choi, Vaishant Kameswaran).

## Status

**Active.**
The vendor blog's newest post is the Greptile v6 launch, posted 2026-12-23.
Latest release: v6, announced 2026-12-23 alongside Validation Bench v0.1.

## Strengths

- **The learning loop is the moat**: rules distilled from real human review comments (transaction handling, logging patterns, security whitelists) compound per team and travel nowhere else.
- Review-only focus is a defensible position when authoring agents commoditize; everything writes code, few verify it independently.
- Vendor-reported scale gives some comfort: 180,000+ bugs prevented in one month per the Series A post, with named customers willing to be quoted.
- The engineering provenance is public: the founders documented their AST-parse, docstring-embedding, agentic-search pipeline on HN at launch (it uses tree-sitter), limitations included.

## Cautions

- **Credit pricing has already drawn blood**: an April 2026 "Greptile's New Pricing Is Predatory" site hit HN, and its thread includes claims that free-tier promises to open source contributors were not honored; treat the OSS-free policy as unverified until confirmed with them.
- All quality claims (3x more critical bugs caught in v3 than v2, benchmark wins) are vendor-run; since December 2026 they ride Validation Bench, whose dataset, graders, and harness the vendor publishes for reproduction, but the ground truth, grading, and exclusion calls remain the vendor's own, so the v6 recall figures still have no independent replication.
- The index is post-commit; review-time working trees and unmerged dependencies are not what the graph sees.
- Early reliability was rough (launch-day outages and wrong-answer reports on HN in March 2024); the company has clearly iterated, but C++ templates and similar corners were weak points at launch.

## Pricing

**Metered credits mean the reviewer's bill scales with your PR velocity, not your headcount, and since October 2026 that is literally true: Pro has no seat fees at all.**
Pro is pay as you go at $1 per credit with credits shared across the whole organization and unlimited developers, and it now starts with 100 free credits valid two weeks (as of 2026-12-26).
Core, a plan the pricing page carries by December 2026, is $100 per month for one developer with unlimited Lite reviews, anything beyond Lite billing credits; it replaced the retired Starter plan, which had been free for one active developer with 50 credits per month.
Review depth is now Lite at 0.25 credits (Pro, through Auto mode only), Base at 1, Plus at 3, Apex at 10, and Auto at about 1.5, with TREX runs and Security Guard runs at 3 credits each, selectable per review or by rule for large or high-risk PRs. Signing in with ChatGPT on Pro or Core takes 80 percent off eligible credit costs (pricing page as of 2026-12-30).
A startup program gives pre-Series A startups with 20 or fewer employees and under $2M revenue 500 free credits a month for 6 months.
Free usage for qualified open source projects is advertised but, per the caution above, community reports dispute how this lands in practice.
Self-hosted enterprise and bulk API pricing are custom.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | Starter, Pro | Baseline: Starter free for one active developer (50 credits/mo), Pro $30/seat/mo with 50 credits included, extra credits $1 each, TREX reviews 3 credits; re-verified unchanged 2026-10-10. | [greptile.com](https://greptile.com/) |
| 2026-09-25 | Review depth tiers | Introduced Base (1 credit), Plus (3), and Apex (10) credits per review; Starter and Pro plan prices unchanged. | [greptile.com/blog/introducing-plus-and-apex](https://www.greptile.com/blog/introducing-plus-and-apex) |
| 2026-10 | Pro | Pro dropped the $30/seat/mo plan (50 credits included per seat): Pro is now $1 per credit with no seat fees, credits shared across the organization; Starter unchanged (free, one developer, 50 credits/mo); review-depth tiers unchanged; new startup program (500 free credits/mo for 6 months). Re-verified on the pricing page 2026-10-24. | [greptile.com/pricing](https://www.greptile.com/pricing) |
| 2026-12-26 | Starter, Pro, Core | Starter (free, one developer, 50 credits/mo) left the plan table; new Core plan at $100/month for one developer with unlimited Lite reviews; Pro unchanged at $1 per credit with no seat fees, both paid plans starting with 100 free credits valid 2 weeks; Lite (0.25 credit) and Auto (about 1.5) review tiers added; startup program adds a 20-or-fewer-employees condition. | [greptile.com/pricing](https://www.greptile.com/pricing) |

## Compared to

- [Sourcegraph code context platform](../../context-engines/sourcegraph-code-context/index.md): retrieval infrastructure priced at org level for any agent; choose Greptile when you want the reviewer and validator, not the index.
- [CodeRabbit](../coderabbit/index.md): the closest review-first rival with heavier marketing footprint; Greptile's differentiators are the learned-rules loop and self-hosting.
- [Augment Code](../../context-engines/augment-code/index.md): sells a full authoring-plus-review factory; choose Greptile when you want review independent of the tools that wrote the code.

## Bottom line

**Recommended for teams whose bottleneck is review throughput on a growing PR flood, especially with multiple coding agents authoring changes.**
Not for individuals priced out by per-credit metering or maintainers who need the OSS-free promise in writing.
My disagreeable claim: the graph index everyone credits Greptile for is the least valuable part of the product, and if a competitor shipped an identical index tomorrow with none of the learned-comment corpus, it would lose to Greptile on house-rule enforcement every time.

## Changes

- 2026-08-24 - Created among the seed notes of the Context engines category.
- 2026-08-30 - Moved into the new Code review category on category-fit grounds, with see-also links updated to its new siblings.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-10-16 - Rotation re-verification: recorded the Plus and Apex review-depth tiers (September 25, 2026, Base 1 credit, Plus 3, Apex 10) in Pricing with a Price history row, and the Claude Code plugin plus /greploop agent-iteration integration from the homepage; every cited URL re-fetched live, plan prices unchanged.
- 2026-10-24 - Rotation re-verification: recorded the $50M Series B led by Menlo Ventures (announced October 19, 2026, $750M valuation, Deedy Das joining the board) in Status, and the Pro restructure from $30/seat to $1-per-credit with no seat fees and a 500-credits startup program in Pricing with a Price history row; every cited URL re-fetched live.
- 2026-11-01 - Rotation re-verification: every cited URL re-fetched live; all prices unchanged (Starter free, Pro $1 per credit with no seat fees, Base 1, Plus 3, Apex 10, the 500-credit startup program), the 22,000-plus-teams homepage claim still displayed, and the Series B, Plus-and-Apex, and Series A posts unchanged; the Enterprise row now also names GitLab Self-Managed, Bitbucket Data Center, Gitea, and Perforce P4 beside GitHub, recorded in What it is.
- 2026-11-08 - Rotation re-verification: every cited URL re-fetched live; all prices unchanged (Starter free for one developer with 50 credits, Pro $1 per credit with no seat fees, Base 1, Plus 3, Apex 10, the startup program's 500 free credits a month), the 22,000-plus-teams homepage claim and the Enterprise forge row (GitLab Self-Managed, Bitbucket Data Center, Gitea, Perforce P4) still displayed, the YC directory still listing a team of 35 and Active status, and both HN threads unchanged (253 and 17 points); no factual drift.
- 2026-11-15 - Rotation re-verification: every cited URL re-fetched live; all prices unchanged (Starter free, Pro $1 per credit with no seat fees, Base 1, Plus 3, Apex 10, the 500-credit startup program), the 22,000-plus-teams homepage claim and the Enterprise forge row still displayed, the YC directory still listing a team of 35 and Active status, both HN threads unchanged (253 and 17 points), and the November 9, 2026 PR-inbox launch (merge checks, code tour, per-PR chat, bulk approve and merge) recorded in Status.
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched live; all prices unchanged (Starter free, Pro $1 per credit with no seat fees, Base 1, Plus 3, Apex 10, the 500-credit startup program), the 22,000-plus-teams homepage claim and the Enterprise forge row still displayed, the YC directory still listing a team of 35 and Active status, and both HN threads unchanged (253 and 17 points); no factual drift.
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched live; all prices unchanged (Starter free, Pro $1 per credit with no seat fees, Base 1, Plus 3, Apex 10, the 500-credit startup program), the 22,000-plus-teams homepage claim and the Enterprise forge row still displayed, the YC directory still listing a team of 35 and Active status, and both HN threads unchanged (253 and 17 points), and the vendor blog listing no post newer than a November 19, 2026 computer-use benchmark piece after the November 9 PR inbox post; no factual drift.
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched live; all prices unchanged (Starter free, Pro $1 per credit with no seat fees, Base 1, Plus 3, Apex 10, the 500-credit startup program), the 22,000-plus-teams homepage claim and the Enterprise forge row still displayed, the YC directory still listing 35 employees and Active status with the 2023 founding and the three founders named, and both HN threads unchanged (253 and 17 points), and the vendor blog still listing no post newer than the November 19, 2026 computer-use benchmark piece; no factual drift.
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched live; all prices unchanged (Starter free, Pro $1 per credit with no seat fees, Base 1, Plus 3, Apex 10, the 500-credit startup program), the 22,000-plus-teams homepage claim and the Enterprise forge row still displayed, the YC directory still listing 35 employees and Active status, and both HN threads unchanged (253 and 17 points), and the vendor blog still listing no post newer than the November 19, 2026 computer-use benchmark piece; no factual drift.
- 2026-12-26 - See also gained the Validation Bench link after the evaluation-review category admitted the benchmark the same day.
- 2026-12-26 - Rotation re-verification: recorded Greptile v6 (December 23, 2026, a rebuilt reviewer combining multiple frontier models per review) and Validation Bench v0.1 (1,046 verified bugs across 168 pull requests from 36 open-source repositories, dataset, graders, and harness published on GitHub, v6 Apex 83.3 percent recall at 81.5 percent precision, v6 Base 69.8 percent at $1 per review) in Status, alongside the homepage FAQ's new 2-percent-of-GitHub-pull-requests claim, and the pricing restructure (Starter retired, Core added at $100/month with unlimited Lite reviews, both paid plans starting with 100 free credits valid two weeks, Lite and Auto credit tiers, the startup program's 20-or-fewer-employees condition) in Pricing with a Price history row; every cited URL re-fetched live, the 22,000-plus-teams claim, the Enterprise forge row, the YC record (35 employees, Active), and both HN threads (253 and 17 points) standing.
- 2026-12-30 - Rotation re-verification: every cited URL re-fetched live; prices unchanged (Pro $1 per credit, Core $100/month with unlimited Lite reviews, both starting with 100 free credits, the startup program's condition, the Perforce forge row), the homepage's 22,000-plus-teams and 2-percent-of-GitHub-pull-requests claims still displayed, the YC record (35 employees, Active) standing, and both HN threads unchanged (253 and 17 points); recorded the new sign-in-with-ChatGPT discount (80 percent off eligible credit costs on Pro or Core, pricing page as of 2026-12-30).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Code Review Feature Matrix](../code-review-feature-matrix/index.md) - the category comparison this note joins
- [Sourcegraph code context platform](../../context-engines/sourcegraph-code-context/index.md) - the infra-only end of the same indexed-codebase bet
- [Semantic code search in coding tools](../../retrieval/semantic-code-search/index.md) - why graph indexes beat plain embeddings on cross-file questions
- [Tree-sitter code chunking](../../retrieval/tree-sitter-chunking/index.md) - the parsing layer Greptile's indexer builds on
- [Claude Code](../../harnesses/claude-code/index.md) - the agent most often on the receiving end of Greptile comments
- [Validation Bench](../../evaluation-review/validation-bench/index.md) - the vendor-run benchmark the quality claims above now ride

## References

- https://greptile.com/ - product surface, customer claims, and the pricing FAQ
- https://www.greptile.com/pricing - the plan table: Pro at $1 per credit with no seat fees, Core at $100 per month with unlimited Lite reviews, 100 free credits on both paid plans, the Lite and Auto review tiers, the startup program, and the Enterprise forge row
- https://www.greptile.com/blog/greptile-v6 - the December 23, 2026 v6 launch post: a rebuilt reviewer combining multiple frontier models per review, and Validation Bench v0.1 with its dataset, graders, and harness published on GitHub
- https://www.greptile.com/blog/introducing-plus-and-apex - the September 25, 2026 review-depth-tier launch post grounding the Price history row
- https://www.greptile.com/blog/series-a - the Series A post grounding the 180,000-plus bugs-prevented claim in Strengths
- https://www.ycombinator.com/companies/greptile - YC W24 batch, founding year, founders, and team size
- https://news.ycombinator.com/item?id=39604961 - the launch thread: the AST-parse, docstring-embedding, agentic-search pipeline and the early criticism
- https://news.ycombinator.com/item?id=47966075 - the critical "predatory pricing" thread and OSS-billing allegations
- https://www.greptile.com/blog - the vendor blog listing, the newest post the December 23, 2026 v6 launch
