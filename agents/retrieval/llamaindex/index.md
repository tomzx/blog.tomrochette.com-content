---
title: LlamaIndex
created: 2026-08-24
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, rag, retrieval, frameworks, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers choosing a framework for a RAG pipeline over documents or a codebase.
  Assumes hands-on familiarity with embeddings, vector stores, and chunking.

---

LlamaIndex is an MIT-licensed data framework for building retrieval pipelines and document agents over private data, now the open source arm of a company whose commercial product is the LlamaParse document platform.

**It remains the deepest off-the-shelf retrieval toolkit, but its maker has pivoted to enterprise document OCR, so the framework you build on is no longer the business you are buying from.**

## What it is

The framework provides data connectors, node parsers, indices (vector, property graph, keyword), retrievers, rerankers, query engines, agents, and event-driven workflows, with over 300 integration packages on LlamaHub.
**Code retrieval is a first-class case: the `CodeSplitter` node parser chunks source by tree-sitter language, and a newer `Chunker` node parser delegates to the [Chonkie](../chonkie/index.md) chunking library.**
The company, LlamaIndex (run-llama), sells LlamaParse: a closed platform spanning Parse (agentic OCR, 130+ formats), Extract, Index, Split, and deployed Agents, usable with or without the framework.
In February 2026 the same team also open-sourced [LiteParse](https://github.com/run-llama/liteparse), an Apache-2.0 Rust document parser that reached 12.8k stars by 2026-10-03.

## Status

Active and heavily used.
The `run-llama/llama_index` repository shows 52.5k stars and 8.3k forks as of 2026-10-13, pushed 2026-12-30 at the repository level with 1,966 open issues counting pull requests (GitHub API, as of 2026-12-30; the default branch's latest commit still the Claude Opus 5.6 and Sonnet 5.6 support merge, #25080, dated 2026-12-21, so the push landed off main), with 7,956 commits as of 2026-10-10, and the repository's latest tagged release is v0.14.26 (2026-11-13), the first tagged release since v0.14.25 in September (still latest, re-verified 2026-12-30).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=run-llama/llama_index&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=run-llama/llama_index&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=run-llama/llama_index&type=date&legend=top-left" />
</picture>

**The strategic signal is the pivot, and it deepened: the README's NOTE block now states the current focus is "the best AI-powered engine for document parsing and extraction", with LlamaParse the enterprise platform for agentic OCR and LiteParse the free parser, and ParseBench and ExtractBench added as the team's open parsing benchmarks.**

## Strengths

- **The broadest ingestion-to-query surface in open source RAG**: readers, vector stores, embeddings, and LLM providers are all pluggable.
- Retrieval research ideas ship as usable modules: sentence-window parsing, auto-merging retrievers, hybrid BM25, reciprocal rank fusion, property graph indexes.
- Tree-sitter code chunking is built in, which most general RAG stacks lack.
- MCP support lets LlamaIndex tools and retrievers serve agentic clients directly.

## Cautions

- **The framework is not the revenue**: LlamaParse is, so roadmap priority can drift toward document OCR rather than retrieval fundamentals.
- Community criticism of framework RAG is persistent: the 480-point Octomind thread describes "5 layers of abstraction" for small changes, naming both LangChain and LlamaIndex, and Chonkie's launch claims rivals' chunkers install 80-170MB and chunk up to 33x slower (vendor benchmarks, unverified).
- Docs churn: the README itself warns it lags the documentation, and the dual docs domains make citations rot quickly.
- LlamaParse is a closed SaaS; data leaves your tenant unless you pay for VPC or hybrid deployment.

## Pricing

Framework: free, MIT.
LlamaParse as of 2026-12-22: Pay-as-you-go $0/month with 10,000 credits/month and $1.25 per 1,000 purchased or auto-reloaded credits beyond, Pro $500/month with 500,000 credits every month then $1 per 1,000 purchased or auto-reloaded credits plus a limited-time one-time bonus of 800k credits for business-email domains, Enterprise custom with volume discounts and single-tenant deployment.
A page costs credits by parse tier, 1 on Fast, 3 on Cost-effective, 10 on Agentic, and 25 on Agentic Plus, the four tiers every plan includes.
That is $1.25, $3.75, $12.50, and $31.25 per 1,000 pages on pay-as-you-go and $1.00, $3.00, $10.00, and $25.00 on Pro (both as of 2026-12-22).
Extract, Classify, and Split use credits too, and re-parsing a cached file costs nothing.
The page's Europe region page, at /pricing/europe, carries the same dollar figures (read 2026-12-22).
The Starter tier ($50/month with 40,000 credits) that this note tracked since September no longer appears on the pricing page, and the $1.50-per-1,000 pay-as-you-go overage introduced on 2026-11-19 was cut back to $1.25 per 1,000 by the 2026-12-22 read.
**You can use the OSS framework forever without LlamaParse; you just stop receiving the maintained parsing and managed index parts.**

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | LlamaParse | Baseline: framework free (MIT); LlamaParse Free (10k credits/mo), Starter $50/mo (40k), Pro $500/mo (400k), Enterprise custom, credits at $1.25 per 1,000. | [llamaindex.ai/pricing](https://www.llamaindex.ai/pricing) |
| 2026-11-19 | LlamaParse | Starter ($50/mo, 40k credits) removed from the pricing page; Free renamed Pay-as-you-go with a $1.50-per-1,000-credits overage (the $1.25 per 1,000 rate now belongs to the Pro plan's overage); Pro $500/mo unchanged with the limited-time 800k-credit bonus still listed. | [llamaindex.ai/pricing](https://www.llamaindex.ai/pricing) |
| 2026-12-22 | LlamaParse | Pay-as-you-go overage $1.50 -> $1.25 per 1,000 credits; Pro included credits 400,000 -> 500,000 per month with the Pro overage $1.25 -> $1.00 per 1,000 credits; the per-page credit table (Fast 1, Cost-effective 3, Agentic 10, Agentic Plus 25) and the one-time 800k bonus unchanged. | [llamaindex.ai/pricing](https://www.llamaindex.ai/pricing) |

## Compared to

- [LangChain](../langchain/index.md): wider agent platform with its own coding agent; choose it for orchestration-heavy systems, LlamaIndex for retrieval-heavy ones.
- A hand-rolled stack: Continue's custom code RAG guide (LanceDB plus a code embedding model plus an MCP server) replaces most of what a framework buys, in a few hundred lines you fully control.
- Raw provider SDKs: for a single-provider, single-corpus app, the abstraction tax is genuine and the HN thread above documents it.

## Bottom line

**Recommended for document-heavy RAG where ingestion variety and retrieval experiments matter, and for teams that want research-grade retrievers pre-built.**
I would not start a new code-search product on LlamaIndex in 2026: the coding tools that actually shipped retrieval built it by hand or stripped it back out, and I think the framework era of RAG is closing as agentic search eats indexed retrieval.
That claim is arguable, which is the point.

## Changes

- 2026-08-24 - Created among the four retrieval notes of the research index seeding run.
- 2026-09-06 - Added the LiteParse sentence and repository reference after folding the LiteParse candidate into the note.
- 2026-09-16 - Linked the new Chonkie note at the existing Chunker mention.
- 2026-09-18 - Refreshed volatile facts for the 2026-09-18 verification: 52.2k stars, 8.2k forks, 216 open issues (802 counting pull requests), 7,938 commits, and LiteParse at 12,325 stars, LlamaParse pricing re-confirmed unchanged.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-25 - Refreshed volatile facts: 231 open issues (858 counting pull requests), 7,943 commits, and LiteParse at 12,611 stars; LlamaParse pricing re-confirmed unchanged.
- 2026-10-07 - Added the run-llama/llama_index star history chart to the Status section.
- 2026-10-10 - Corrected the pivot wording: the README's NOTE block now states the focus is an AI-powered document parsing and extraction engine with LlamaParse the enterprise platform, LiteParse the free parser, and ParseBench and ExtractBench as open parsing benchmarks, replacing the "document agent and OCR platform" phrasing, and refreshed the repository numbers (52.5k stars, 270 open issues, 7,956 commits).
- 2026-10-11 - Reworded banned-term words out of the prose and refreshed the volatile numbers (271 open issues, 902 counting pull requests, LiteParse 12,824 stars); LlamaParse pricing re-verified unchanged.
- 2026-10-13 - Recorded the LlamaParse Pro plan's limited-time one-time bonus (800k credits listed at $1,000, business-email domains only) on tier prices otherwise unchanged.
- 2026-10-22 - Refreshed the repository activity (pushed 2026-10-21, 1,020 open issues counting pull requests).
- 2026-10-24 - Refreshed the repository activity (pushed 2026-10-23, 1,051 open issues counting pull requests).
- 2026-10-27 - Refreshed the repository activity (pushed 2026-10-26, 1,093 open issues counting pull requests).
- 2026-10-31 - Refreshed the repository activity (1,149 open issues counting pull requests); the push date is unchanged at 2026-10-26.
- 2026-11-03 - Rotation re-verification re-fetched every cited URL live (the README's parsing-engine NOTE block, LiteParse, the docs root, which now carries a banner renaming the former LlamaCloud hosted platform to LlamaParse, consistent with the note's platform naming, the CodeSplitter and Chonkie-wrapping Chunker node-parser pages, LlamaParse tier prices unchanged, the Octomind thread at 480 points, and the Chonkie launch thread all unchanged in claims); the repository activity refreshed to 1,201 open issues counting pull requests with the push date unchanged at 2026-10-26.
- 2026-11-07 - Refreshed the repository activity (pushed 2026-11-06, 1,307 open issues counting pull requests); all claims untouched since the 2026-11-03 rotation.
- 2026-11-12 - Refreshed the repository activity (pushed 2026-11-11, 1,364 open issues counting pull requests); all claims untouched since the 2026-11-03 rotation.
- 2026-11-14 - Refreshed the repository activity (pushed 2026-11-14, 1,403 open issues counting pull requests) and recorded the repository's latest tagged release moving to v0.14.26 (2026-11-13); all other claims untouched since the 2026-11-03 rotation.
- 2026-11-19 - Rotation re-verification re-fetched every cited URL live (the README's parsing-engine NOTE block, the docs root still carrying the LlamaCloud-is-now-LlamaParse rename banner and the LiteParse, ParseBench, and ExtractBench listings, LiteParse, the CodeSplitter and Chonkie-wrapping Chunker node-parser pages, the Octomind thread at 480 points, and the Chonkie launch thread at 151 points all unchanged; the repository re-read at pushed 2026-11-14 with 1,492 open issues counting pull requests, v0.14.26 still the latest tagged release, and the default branch's latest commit still dated 2026-11-14 per the pushed-equals-verified digest ruling) and the pricing re-fetch found the page changed, recorded separately below.
- 2026-11-19 - Recorded the LlamaParse pricing page's restructure: the Starter tier ($50/mo, 40k credits) no longer appears, the Free plan is renamed Pay-as-you-go with a $1.50-per-1,000-credits overage, and the $1.25 per 1,000 rate now belongs to the Pro plan's overage while Pro $500/mo and the limited-time 800k-credit bonus stay listed; appended the price history row and rewrote the Pricing section.
- 2026-11-21 - Refreshed the repository activity (pushed 2026-11-20 at the repository level with the default branch's latest commit still dated 2026-11-14, 1,512 open issues counting pull requests); v0.14.26 remains the latest tagged release and all other claims untouched since the 2026-11-19 rotation.
- 2026-11-29 - Refreshed the repository activity (pushed 2026-11-26 at the repository level with the default branch's latest commit a lock file maintenance commit of 2026-11-26, its first since 2026-11-14, 1,626 open issues counting pull requests); v0.14.26 remains the latest tagged release and all other claims untouched since the 2026-11-19 rotation.
- 2026-12-01 - Refreshed the repository activity (pushed 2026-12-01 with the default branch's latest commit a google-genai finish-reasons fix, 1,634 open issues); the latest tagged release is still v0.14.26 and llama-index-core still 0.14.26 on PyPI.
- 2026-12-03 - Refreshed the repository activity (pushed 2026-12-03 at the repository level with the default branch's latest commit a dev-lock dependency drop, #24678, 1,667 open issues); the latest tagged release is still v0.14.26.
- 2026-12-05 - Refreshed the repository activity (pushed 2026-12-04 at the repository level, a push off main, with the default branch's latest commit still the dev-lock dependency drop of 2026-12-02, #24678, and 1,691 open issues counting pull requests); the latest tagged release is still v0.14.26, and LlamaParse's pay-as-you-go and Pro tiers re-verified unchanged, with the page's regional and per-page credit tables left for the next full read.
- 2026-12-05 - Recorded the per-page credit table the pricing page states beside its tiers: Fast 1, Cost-effective 3, Agentic 10, and Agentic Plus 25 credits a page, which is $1.50 to $37.50 per 1,000 pages on pay-as-you-go and $1.25 to $31.25 on Pro, with the Europe region page carrying the same dollar figures and no tier price moved.
- 2026-12-08 - Refreshed the repository activity (pushed 2026-12-08 at the repository level, a push off main, with the default branch's latest commit still the dev-lock dependency drop of 2026-12-02, #24678, and 1,750 open issues counting pull requests); the latest tagged release is still v0.14.26.
- 2026-12-09 - Rotation re-verification re-fetched every cited URL live (the README's parsing-engine NOTE block, the docs root still carrying the LlamaCloud-is-now-LlamaParse rename banner, LiteParse now pushed 2026-12-09, the CodeSplitter and Chonkie-wrapping Chunker node-parser page, LlamaParse's tiers and per-page credit table unchanged with the Europe page carrying the same figures, the Octomind thread still at 480 points, and the Chonkie launch thread still at 151 points, all unchanged in claims); the repository re-read at pushed 2026-12-08 with 1,761 open issues counting pull requests, the default branch's latest commit still the dev-lock dependency drop of 2026-12-02 (#24678), and v0.14.26 still the latest tagged release.

- 2026-12-12 - Refreshed the repository activity (pushed 2026-12-11 at the repository level with 1,788 open issues, the default branch's latest commit still the 2026-12-02 dev-lock dependency drop) and the rotation re-verification re-fetched every cited URL live (the repository README still carrying the parsing-engine focus note and ParseBench and ExtractBench, liteparse pushed on to 2026-12-12, the docs root still carrying the LlamaCloud-is-now-LlamaParse banner, the node-parsers page still listing CodeSplitter and Chunker, both pricing pages restating the pay-as-you-go, Pro, and Enterprise tiers and the credit table unchanged with the Starter templates feature row the only Starter hit, and both HN items live); all grounded claims unchanged.
- 2026-12-15 - Refreshed the repository activity (pushed 2026-12-14 at the repository level with 1,826 open issues counting pull requests, the default branch's latest commit the lock-file maintenance merge #24675 of 2026-12-14, so the push landed on main); v0.14.26 remains the latest tagged release.
- 2026-12-17 - Refreshed the repository activity (pushed 2026-12-16 at the repository level with the default branch's latest commit the lock-file maintenance merge, #24929, dated 2026-12-16, 1,760 open issues counting pull requests); v0.14.26 remains the latest tagged release.
- 2026-12-22 - Rotation re-verification re-fetched every cited URL live (the docs root still carrying the LlamaCloud-is-now-LlamaParse rename banner, the node-parsers page still documenting CodeSplitter and the Chonkie-wrapping Chunker, both pricing pages live, and both HN threads live), with the pricing re-read finding the page changed, recorded separately below.
- 2026-12-22 - Recorded the LlamaParse pricing change: the pay-as-you-go overage moved $1.50 to $1.25 per 1,000 credits, Pro's included credits moved 400,000 to 500,000 a month with its overage moving $1.25 to $1 per 1,000 credits, and the per-page credit table and the one-time 800k bonus stayed listed; appended the price history row and rewrote the Pricing section.
- 2026-12-28 - Rotation re-verification re-fetched every cited URL live and re-read the pricing pages figure by figure (the US page's pay-as-you-go, Pro, and Enterprise tiers, the $1.25 and $1 per-1,000 overages, the 500,000 monthly Pro credits, the one-time 800k bonus, and the 1, 3, 10, and 25-credit page table all unchanged, the Europe page carrying the same figures, no Starter tier), re-checked the README's parsing-engine focus note, the docs root's LlamaCloud-is-now-LlamaParse banner, the node-parsers page's CodeSplitter and Chonkie-wrapping Chunker, and both HN threads at 480 and 151 points, and re-read the repository at pushed 2026-12-22 unchanged with 1,940 open issues counting pull requests and v0.14.26 still the latest tagged release; no price moved.
- 2026-12-30 - Rotation re-verification re-fetched every cited URL live (the README's parsing-engine NOTE block re-checked word for word, the docs root still carrying the LlamaCloud-is-now-LlamaParse banner, the node-parsers page still documenting CodeSplitter and the Chonkie-wrapping Chunker, both pricing pages re-read figure by figure with no tier, overage, credit-table, or bonus figure moved, and both HN threads live) and refreshed the repository activity (pushed 2026-12-30 at the repository level, a push off main with the default branch's latest commit still the Claude Opus 5.6 and Sonnet 5.6 support merge, #25080, dated 2026-12-21, 1,966 open issues counting pull requests); v0.14.26 remains the latest tagged release.

## See also

- [LangChain](../langchain/index.md) - the other giant framework, now with a shipped coding-agent entry
- [Aider](../../harnesses/aider/index.md) - shipping retrieval without embeddings, via a graph-ranked repo map
- [VS Code Copilot](../../surfaces/vscode-copilot/index.md) - semantic code indexing as shipped by a mainstream tool
- [The Importance of Context When Interacting with LLMs](../../../the-importance-of-context-when-interacting-with-llms/index.md) - why retrieval quality dominates raw model choice

## References

- https://github.com/run-llama/llama_index - repository scale (52.5k stars), MIT license, the README's parsing-engine focus note and ParseBench and ExtractBench benchmarks (re-verified unchanged 2026-12-30), pushed 2026-12-30 at the repository level with the default branch's latest commit still the Claude Opus 5.6 and Sonnet 5.6 support merge dated 2026-12-21 (#25080), latest tagged release v0.14.26 (2026-11-13) (GitHub API, as of 2026-12-30)
- https://github.com/run-llama/liteparse - the open-source Rust parser sibling, 12,824 stars (as of 2026-10-11), Apache-2.0, pushed 2026-12-26 (GitHub API, as of 2026-12-28)
- https://docs.llamaindex.ai/en/stable/ - framework documentation structure: RAG pipeline, agents, workflows, LlamaParse (re-verified live 2026-12-28; the docs root still carries the LlamaCloud-is-now-LlamaParse rename banner)
- https://developers.llamaindex.ai/python/framework/module_guides/loading/node_parsers/modules/ - CodeSplitter (tree-sitter) and Chunker (Chonkie) node parsers (re-verified unchanged 2026-12-28)
- https://www.llamaindex.ai/pricing - LlamaParse tiers as of 2026-12-22 (re-read unchanged figure by figure 2026-12-28 with the per-page credit table read: Fast 1, Cost-effective 3, Agentic 10, and Agentic Plus 25 credits a page): Pay-as-you-go $0 (10k credits/mo, then $1.25 per 1,000 purchased or auto-reloaded credits), Pro $500/mo (500,000 credits every month, then $1 per 1,000, limited-time one-time 800k-credit bonus), Enterprise custom, Starter no longer listed (previously recorded 2026-09-18, 2026-10-13, and 2026-11-03 with the Starter tier present; the 2026-11-19, 2026-12-09, and 2026-12-12 readings carried the $1.50 pay-as-you-go overage and the 400k-credit Pro plan)
- https://www.llamaindex.ai/pricing/europe - the pricing page's Europe region page, carrying the same dollar figures as the US page (fetched 2026-12-09, re-fetched 2026-12-28)
- https://news.ycombinator.com/item?id=40739982 - critical framework-RAG discussion naming LlamaIndex, with the LangChain CEO response
- https://news.ycombinator.com/item?id=44225930 - Chonkie launch with benchmark claims against LlamaIndex and LangChain chunking
