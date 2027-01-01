---
title: LangChain
created: 2026-08-24
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, rag, agents, frameworks, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers selecting an agent or RAG framework, assumed to have shipped at least one LLM application and to know the 2024 abstraction criticism.

---

LangChain is the largest open source LLM application framework, repositioned in 2026 as an "agent engineering platform" spanning the create_agent harness, LangGraph orchestration, Deep Agents, and a terminal coding agent called dcode.

**The coding-agent angle is now concrete and first-party: LangChain ships its own terminal coding agent, which moves it from "tooling you might build on" to "competitor in your harness choice".**

## What it is

The MIT-licensed OSS stack has three layers: LangChain's `create_agent` (a minimal model plus tools plus middleware harness), LangGraph (low-level durable agent workflows), and Deep Agents (batteries-included planning, subagents, virtual filesystem, context compression).
**Deep Agents Code (`dcode`) is an open source terminal coding agent with persistent memory, skills, subagents, remote sandboxes, and approval gates, installable independently of any LangChain service.**
The commercial side is LangSmith: tracing, evaluation, deployment, sandboxes, and the no-code Fleet agents.

## Status

Active and dominant by footprint.
The `langchain-ai/langchain` repository shows 147.8k stars (147,789) and 24.8k forks as of 2026-10-13, extending the recovery above the 147.4k recorded 2026-10-09, with 17,455 commits last counted 2026-12-27 and a repository-level push on 2027-01-01, a push off master with the default branch's latest commit unchanged at the model-profiles data refresh, #42725, dated 2026-12-31, while the releases list's newest tag stays a core package, langchain-core==1.9.8 (published 2026-12-29, re-read unchanged 2027-01-01, 2026-12-30, and 2026-12-31), two days after langchain-core==1.9.7 (published 2026-12-26), which followed the integration tag langchain-anthropic==1.9.3 (published 2026-12-22), which followed the 2026-12-21 train, langchain==1.7.1, langchain-openrouter==0.3.1, langchain-fireworks==1.8.3, langchain-core==1.9.6, and langchain-anthropic==1.9.2, past langchain-fireworks==1.8.2 (published 2026-12-18), langchain-openai==1.8.11 (published 2026-12-17), and the meta-package itself, langchain==1.7.0 (published 2026-12-15), and langchain-openai==1.8.10 and langchain-core==1.9.5 (both 2026-12-14), and PyPI serves the langchain meta-package at 1.7.1 (published 2026-12-21) and langchain-core at 1.9.8 (published 2026-12-29, whose notes keep declared message fields when converting message dicts), after 1.9.7 (published 2026-12-26, defaulting `BaseTool.args` to empty properties) and 1.9.6 (published 2026-12-21, adding Python 3.15 support and cutting traced-run input re-sends) and 1.7.0 and 1.9.5 (published 2026-12-15 and 2026-12-14), after 1.6.0 and 1.9.4 (both 2026-12-10), 1.9.4 bumping the LangSmith and LangGraph SDK minimums, after 1.5.3 and 1.9.3 (both 2026-12-09), 1.9.3 raising `IncompleteStreamError` when a stream ends without a finish signal, keeping the cancel message when ending cancelled `agenerate` runs, and accepting a single message as model input, 1.9.2 (2026-12-07), which ends chat model runs when `ainvoke` is cancelled, 1.9.1 (2026-12-04), and 1.9.0 (2026-12-03), which gives every message a generated id by default (GitHub and PyPI, as of 2027-01-01).
The next-day recovery supports the reading that the dip was GitHub's periodic removal of bulk-created accounts, not an adoption signal.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=langchain-ai/langchain&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=langchain-ai/langchain&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=langchain-ai/langchain&type=date&legend=top-left" />
</picture>

**The telling history: after the 2024 "death by abstraction" wave, the company publicly moved to lower-level primitives (LangGraph, then create_agent), and is now climbing back up with Deep Agents, dcode, and OpenWiki, a CLI that writes agent wikis for coding agents.**

## Strengths

- **The most portable model interface in the field**: one API across OpenAI, Anthropic, Google, Bedrock, Ollama, and dozens more, which is the layer that actually resists churn.
- Retrieval docs now teach agentic RAG (2-step, agentic, hybrid) instead of pushing one big retrieval chain.
- dcode inherits Deep Agents' context compression and subagents, and runs with any provider key you own.
- LangSmith evaluation and tracing remain the most mature observability pair for agents built this way.

## Cautions

- **Trust debt is the core risk**: the Octomind post (480 points, 297 comments) documents teams abandoning the framework for leaky abstractions, and while the CEO responded by moving investment lower-level, every new layer (Deep Agents, dcode) asks users to be burned twice.
- Ecosystem sprawl: choosing between LangChain, LangGraph, and Deep Agents is genuine design work, and the docs themselves need a decision tree for it.
- The retrieval stack is generic text RAG: the current text splitters catalog offers separator-based code splitting only, with no AST chunker.
- The polished experience assumes LangSmith, a paid SaaS, for tracing and evaluation.

## Pricing

OSS (LangChain, LangGraph, Deep Agents, dcode): free, MIT.
LangSmith as of 2026-11-29 (re-verified unchanged 2026-12-23, 2026-12-17, and 2026-12-05): Developer $0 with 5k base traces/month, Plus $39/seat/month with 10k base traces, Enterprise custom, with usage metered in LangChain Standard Units at $1.00 per LSU across Deployment, Sandboxes, Engine, and Fleet.
**The framework is free forever; the operations layer around it is where the bill lives.**

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | LangSmith | Baseline: OSS free (MIT); LangSmith Developer $0 (5k traces/mo), Plus $39/seat/mo (10k traces), Enterprise custom, metered units LCU $1.50 and LSU $1.00. | [langchain.com/pricing](https://www.langchain.com/pricing) |
| 2026-10-02 | LangSmith | The LCU ($1.50) line item no longer appears on the pricing page; usage metering is consolidated in LSUs at $1.00, plan prices unchanged. | [langchain.com/pricing](https://www.langchain.com/pricing) |

## Compared to

- [LlamaIndex](../llamaindex/index.md): deeper retrieval modules, thinner agent platform; pair them or split by primary need.
- Established terminal harnesses (Claude Code, Codex, OpenCode): dcode is a credible new entrant but the incumbents have years of editor, CI, and workflow integration.
- Hand-rolled agent loops: for a single provider and a stable tool set, direct SDK plus a loop avoids the abstraction tax the HN thread documents.

## Bottom line

**Recommended for teams building multi-provider agent systems who will also adopt LangSmith, and for anyone wanting an ownable coding agent they can fork rather than subscribe to.**
I would not pick LangChain in 2026 purely for RAG, its original job: retrieval has commoditized into provider APIs and agentic search, and the differentiating value has moved to the harness and evaluation layers.
Disagree if you like; the retrieval-first framing is my call, not the docs'.

## Changes

- 2026-08-24 - Created among the seed notes of the Retrieval category.
- 2026-09-18 - Refreshed volatile facts for the 2026-09-18 verification: 146.6k stars, 24.5k forks, 16,782 commits, LangSmith pricing re-confirmed unchanged.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-25 - Refreshed volatile facts: 147.0k stars, 24.6k forks, 16,852 commits as of 2026-09-25; LangSmith pricing re-confirmed unchanged.
- 2026-10-02 - Recorded the LangSmith pricing page consolidating metering in LSUs at $1.00 with the LCU ($1.50) line item gone, appended the price history row, and refreshed the repository numbers (147.4k stars, 24.7k forks, 16,908 commits).
- 2026-10-07 - Added the langchain-ai/langchain star history chart to the Status section.
- 2026-10-09 - Recorded the first star-count decline in the note's tracking, 147.4k (147,424) as of 2026-10-09 against 147.5k recorded 2026-10-07, and re-verified LangSmith pricing unchanged.
- 2026-10-10 - Recorded the star count recovering to 147.5k (147,536) one day after the first recorded decline, supporting the bulk-account-removal reading, with commits refreshed to 16,965.
- 2026-10-11 - Reworded a banned-term word out of the thesis and refreshed the volatile numbers (147.6k stars, 147,579, as of 2026-10-11); LangSmith pricing re-verified unchanged.
- 2026-10-22 - Rotation re-verification re-fetched every cited URL live (the dcode docs, the retrieval architectures page, the Octomind thread, and LangSmith pricing all unchanged), refreshed the repository activity (17,048 commits, pushed 2026-10-22), and re-confirmed the text-splitters catalog still has no AST chunker.
- 2026-10-24 - Refreshed the repository activity (17,059 commits, pushed 2026-10-24); pricing and docs claims untouched since the 2026-10-22 rotation.
- 2026-10-25 - Refreshed the repository activity (17,067 commits, pushed 2026-10-25).
- 2026-10-26 - Refreshed the repository activity (17,076 commits, pushed 2026-10-26).
- 2026-10-27 - Refreshed the repository activity (17,083 commits, pushed 2026-10-27).
- 2026-10-31 - Refreshed the repository activity (17,102 commits, pushed 2026-10-31); star and pricing claims untouched since the 2026-10-22 rotation.
- 2026-11-01 - Refreshed the repository activity (17,103 commits, pushed 2026-10-31); star and pricing claims untouched since the 2026-10-22 rotation.
- 2026-11-03 - Refreshed the repository activity (17,123 commits, pushed 2026-11-03); star and pricing claims untouched since the 2026-10-22 rotation.
- 2026-11-04 - Refreshed the repository activity (17,131 commits, pushed 2026-11-04); star and pricing claims untouched since the 2026-10-22 rotation.
- 2026-11-06 - Refreshed the repository activity (17,151 commits, pushed 2026-11-06) and recorded the repository's latest tagged release at langchain-core 1.7.6 (2026-11-05); star and pricing claims untouched since the 2026-10-22 rotation.
- 2026-11-07 - Refreshed the repository activity (17,153 commits, pushed 2026-11-07) and re-fetched the latest tagged release (langchain-core 1.7.6 unchanged); star and pricing claims untouched since the 2026-10-22 rotation.
- 2026-11-12 - Refreshed the repository activity (17,175 commits, pushed 2026-11-12) and recorded the repository's latest tagged release moving to langchain-core 1.8.0 (2026-11-11); star and pricing claims untouched since the 2026-10-22 rotation.
- 2026-11-14 - Refreshed the repository activity (17,201 commits, pushed 2026-11-14); star, pricing, and release claims untouched since the 2026-10-22 rotation, langchain-core 1.8.0 still the latest tagged release.
- 2026-11-17 - Refreshed the repository activity (pushed 2026-11-17) and recorded the repository's latest tagged release moving to langchain-core 1.8.1 (2026-11-15); star and pricing claims untouched since the 2026-10-22 rotation.
- 2026-11-19 - Refreshed the repository activity (pushed 2026-11-19) and recorded the repository's latest tagged release moving to langchain-core 1.8.3 (2026-11-18, via 1.8.2); star and pricing claims untouched since the 2026-10-22 rotation.
- 2026-11-21 - Refreshed the repository activity (pushed 2026-11-21) and recorded the repository's latest tagged release moving to langchain-core 1.8.4 (2026-11-19); star and pricing claims untouched since the 2026-10-22 rotation.
- 2026-11-29 - Rotation re-verification re-fetched every cited URL live (the dcode docs, the retrieval architectures page, the Octomind thread at 480 points and 297 comments, LangSmith pricing, and the text-splitters catalog all unchanged, still with no AST chunker), refreshed the repository activity (17,294 commits, pushed 2026-11-29), and recorded the repository's latest tagged release moving to langchain-core 1.8.5 (2026-11-25); star and pricing claims untouched.
- 2026-12-01 - Refreshed the repository activity (pushed 2026-12-01 with the 1.8.6 core release commit on main while PyPI still served 1.8.5 at fetch time, 17,300 commits).
- 2026-12-03 - Refreshed the repository activity (pushed 2026-12-03 with the default branch's latest commit a content-block standardization fix, #42205, 17,315 commits) while PyPI still serves langchain-core 1.8.5.
- 2026-12-05 - Recorded langchain-core 1.9.0 and 1.9.1 on PyPI (2026-12-03 and 2026-12-04; 1.9.0 gives every message a generated id by default so replays keep message ids stable, at the cost of snapshot tests that assert a null id, and 1.9.1 compares the ids `RemoveMessage` targets, sends explicit cancelled and interrupted run statuses from the tracer, and cleans up after the Python 3.10 removal) and refreshed the repository activity (pushed 2026-12-05 at the repository level, the default branch's latest commit #42277 dated 2026-12-04, 17,340 commits); LangSmith pricing re-verified unchanged.
- 2026-12-08 - Recorded langchain-core 1.9.2 on PyPI (2026-12-07: chat model runs end when `ainvoke` is cancelled) and refreshed the repository activity (pushed 2026-12-08 with the default branch's latest commit a filelock bump in the text-splitters locks, #42327, 17,361 commits).
- 2026-12-09 - Refreshed the repository activity (pushed 2026-12-09 with the default branch's latest commit a docs commit removing the retired Corridor instructions, #42355, 17,367 commits) and recorded the langchain meta-package reaching 1.5.3 on PyPI (published 2026-12-09, after the 1.5.3.dev prereleases), with langchain-core unchanged at 1.9.2.
- 2026-12-10 - Recorded langchain-core 1.9.3 on PyPI (2026-12-09: `IncompleteStreamError` raised when a stream ends without a finish signal, the cancel message kept when ending cancelled `agenerate` runs, image `detail` forwarded in the OpenAI image-block conversion, and a single message accepted as model input) and refreshed the repository activity (pushed 2026-12-10 at the repository level with the default branch's latest commit the Fireworks finish-signal default, #42352, dated 2026-12-09, 17,374 commits).
- 2026-12-11 - Recorded langchain-core 1.9.4 and the langchain meta-package 1.6.0 on PyPI (both published 2026-12-10; 1.9.4 bumps the LangSmith and LangGraph SDK minimums) and refreshed the repository activity (pushed 2026-12-11 at the repository level with the default branch's latest commit the model-profiles data refresh, #42374, dated 2026-12-10, 17,386 commits).

- 2026-12-12 - Refreshed the repository activity (pushed 2026-12-12 with the default branch's latest commit the deprecation of the agent's v3 event streaming hooks, #42405); PyPI unchanged at langchain 1.6.0 and langchain-core 1.9.4.

- 2026-12-13 - Refreshed the repository activity (pushed 2026-12-13 with the default branch's latest commit the model-profiles data refresh, #42440, dated 2026-12-12, 17,399 commits); PyPI unchanged at langchain 1.6.0 and langchain-core 1.9.4.

- 2026-12-14 - Refreshed the repository activity (pushed 2026-12-14 with the default branch's latest commit a performance fix skipping the scrubbing of omitted middleware inputs, #42462, dated 2026-12-13, 17,400 commits), read the releases list for the newest tag's package per the monorepo ruling (it has rotated to langchain-openai==1.8.9, published 2026-12-12, past the meta-package and core tags), and confirmed PyPI unchanged at langchain 1.6.0 and langchain-core 1.9.4.
- 2026-12-15 - Refreshed the repository activity (pushed 2026-12-15 with the default branch's latest commit the langchain-core 1.9.5 release commit, #42478, dated 2026-12-14, 17,412 commits), read the releases list for the newest tag's package per the monorepo ruling (it has rotated to the meta-package itself, langchain==1.7.0, published 2026-12-15, past langchain-openai==1.8.10 and langchain-core==1.9.5 of 2026-12-14), and recorded PyPI moving to langchain 1.7.0 (2026-12-15) and langchain-core 1.9.5 (2026-12-14).
- 2026-12-17 - Rotation re-verification re-fetched every cited URL live, all up with every grounded claim intact (LangSmith pricing unchanged at Plus $39 with 10k base traces and LSU $1.00, the dcode overview unchanged, the retrieval architectures page now reached through a 308 redirect to the deepagents path with the same 2-Step, Agentic, and Hybrid content, the Octomind thread re-read at 480 points and 297 comments, and the text-splitters catalog now served from reference.langchain.com still listing no AST chunker class) and refreshed the repository activity (pushed 2026-12-17 with the default branch's latest commit the Python 3.15 support work, #42385, 17,418 commits); the releases list's newest tag remains the langchain meta-package 1.7.0 of 2026-12-15 and PyPI is unchanged.
- 2026-12-18 - Refreshed the repository activity (pushed 2026-12-18 with the default branch's latest commit the langchain-classic Python 3.15 support work, #42518) and recorded the releases list's newest tag rotating back to an integration package, langchain-openai==1.8.11 (2026-12-17), two days after the meta-package's langchain==1.7.0; PyPI unchanged at langchain==1.7.0 and langchain-core==1.9.5.
- 2026-12-23 - Rotation re-verification re-fetched every cited URL live (LangSmith pricing unchanged at Developer $0 with 5k base traces, Plus $39 with 10k, and LSU $1.00; the dcode overview up with the Deep Agents Code content; the retrieval architectures page still 308-redirecting to the deepagents path with the same 2-Step, Agentic, and Hybrid content; the Octomind thread re-read at 480 points; the text-splitters catalog still listing no AST chunker class), refreshed the repository activity (pushed 2026-12-23 with the default branch's latest commit the langchain-anthropic 1.9.3 release, #42594, dated 2026-12-22, 17,447 commits), read the releases list's newest tag rotating to an integration package again, langchain-anthropic==1.9.3 (2026-12-22), one day after the 2026-12-21 train, and confirmed PyPI unchanged at langchain==1.7.1 and langchain-core==1.9.6.
- 2026-12-26 - Refreshed the repository activity (pushed 2026-12-26 with the default branch's latest commit another model-profiles data refresh, #42645); the releases list's newest tag remains the integration package langchain-anthropic==1.9.3 of 2026-12-22 and PyPI is unchanged at langchain==1.7.1 and langchain-core==1.9.6.
- 2026-12-27 - Refreshed the repository activity (pushed 2026-12-27 with the default branch's latest commit another model-profiles data refresh, #42669, 17,455 commits), read the releases list's newest tag rotating back to a core package, langchain-core==1.9.7 (2026-12-26), four days after the integration tag langchain-anthropic==1.9.3, and recorded PyPI moving to langchain-core 1.9.7 (its notes defaulting `BaseTool.args` to empty properties); PyPI unchanged at langchain==1.7.1.
- 2026-12-29 - Recorded the langchain-core 1.9.8 release (2026-12-29, keeping declared message fields when converting message dicts) and refreshed the repository activity (pushed 2026-12-29 with the default branch's latest commit the 1.9.8 release cut, #42700).
- 2026-12-30 - Refreshed the repository activity (pushed 2026-12-30 with the default branch's latest commit the model-profiles data refresh, #42687, dated 2026-12-29); the releases list still leads with langchain-core==1.9.8 and PyPI is unchanged at langchain==1.7.1 and langchain-core==1.9.8.
- 2026-12-31 - Refreshed the repository activity (pushed 2026-12-31 with the default branch's latest commit the model-profiles data refresh, #42725, dated 2026-12-31); the releases list still leads with langchain-core==1.9.8 and PyPI is unchanged at langchain==1.7.1 and langchain-core==1.9.8.
- 2027-01-01 - Refreshed the repository activity (pushed 2027-01-01 at the repository level, a push off master with the default branch's latest commit unchanged at the model-profiles data refresh, #42725); the releases list still leads with langchain-core==1.9.8 and PyPI is unchanged at langchain==1.7.1 and langchain-core==1.9.8.

## See also

- [LlamaIndex](../llamaindex/index.md) - the retrieval-first counterpart, pivoting to documents
- [Claude Code](../../harnesses/claude-code/index.md) - the harness incumbent that dcode enters against
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where framework vendors now collide with harness vendors
- [The Importance of Context When Interacting with LLMs](../../../the-importance-of-context-when-interacting-with-llms/index.md) - the underlying reason retrieval and context beat raw model choice

## References

- https://github.com/langchain-ai/langchain - repository scale (147.8k stars as of 2026-10-13), MIT license, platform positioning, pushed 2027-01-01 at the repository level (fetched 2027-01-01, a push off master with the default branch's latest commit unchanged at the model-profiles data refresh, #42725, dated 2026-12-31; the releases list's newest tag re-read still a core package, langchain-core==1.9.8 published 2026-12-29, two days after langchain-core==1.9.7 of 2026-12-26, which followed the integration tag langchain-anthropic==1.9.3 of 2026-12-22 and the 2026-12-21 train, langchain==1.7.1, langchain-openrouter==0.3.1, langchain-fireworks==1.8.3, langchain-core==1.9.6, and langchain-anthropic==1.9.2, past langchain-fireworks==1.8.2 of 2026-12-18, langchain-openai==1.8.11 of 2026-12-17, and the langchain meta-package 1.7.0 of 2026-12-15, matching the latest PyPI releases langchain==1.7.1 (2026-12-21) and langchain-core==1.9.8 (2026-12-29), re-fetched 2027-01-01 and 2026-12-29, after langchain-core 1.9.6 of 2026-12-21, 1.7.0 and 1.9.5 of 2026-12-15 and 2026-12-14, 1.6.0 and 1.9.4 of 2026-12-10, 1.5.3 and 1.9.3 of 2026-12-09, 1.9.2 of 2026-12-07, 1.9.1 of 2026-12-04, and 1.9.0 of 2026-12-03; commits last counted 17,455 on 2026-12-27)
- https://github.com/langchain-ai/langchain/releases/tag/langchain-core==1.9.4 - the langchain-core 1.9.4 release notes: the LangSmith and LangGraph SDK minimums bumped (fetched 2026-12-11 through the GitHub API)
- https://github.com/langchain-ai/langchain/releases/tag/langchain-core==1.9.3 - the langchain-core 1.9.3 release notes: `IncompleteStreamError` raised when a stream ends without a finish signal, the cancel message kept when ending cancelled `agenerate` runs, image `detail` forwarded in `convert_to_openai_image_block`, and a single message accepted as model input (fetched 2026-12-10 through the GitHub API)
- https://github.com/langchain-ai/langchain/releases/tag/langchain-core==1.9.0 - the langchain-core 1.9.0 release notes: every message gets a generated id by default, so replays keep message ids stable at the cost of snapshot tests asserting a null id (fetched 2026-12-05)
- https://github.com/langchain-ai/langchain/releases/tag/langchain-core==1.9.2 - the langchain-core 1.9.2 release notes: chat model runs end when `ainvoke` is cancelled, with the batch cancellation test waiting for every run to end (fetched 2026-12-08 through the GitHub API)
- https://docs.langchain.com/oss/deepagents/code/overview.md - dcode, the terminal coding agent built on Deep Agents (re-verified unchanged 2026-12-23, 2026-12-17, and 2026-11-29)
- https://docs.langchain.com/oss/python/langchain/retrieval.md - RAG architectures: 2-step, agentic, hybrid, and the agentic-RAG-first framing (the URL now 308-redirects to docs.langchain.com/oss/python/deepagents/retrieval.md, fetched 2026-12-23 and 2026-12-17 with the same 2-Step, Agentic, and Hybrid architectures at the new path; re-verified unchanged 2026-11-29)
- https://www.langchain.com/pricing - LangSmith tiers and LSU metering, as of 2026-11-29 (re-verified unchanged 2026-12-23, 2026-12-17, 2026-12-05, and 2026-11-29; previously recorded 2026-10-07, 2026-10-09, 2026-10-11, 2026-10-13, 2026-10-19, and 2026-11-25)
- https://news.ycombinator.com/item?id=40739982 - the Octomind critique thread with the CEO's response acknowledging over-abstraction (re-verified 2026-12-23 at 480 points; the 297-comment count last read 2026-12-17; previously 2026-11-29)
- https://python.langchain.com/api_reference/text_splitters/text_splitters/code_splitter.html - the text-splitters package catalog, separator-based code splitting only and no AST chunker class (re-verified 2026-11-29; fetched 2026-12-23 and 2026-12-17 with the URL now redirecting to reference.langchain.com/python/langchain-text-splitters, which lists RecursiveCharacterTextSplitter and no AST chunker class)
