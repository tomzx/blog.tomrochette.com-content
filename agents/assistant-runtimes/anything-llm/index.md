---
title: AnythingLLM
created: 2026-09-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, assistant-runtimes, local-first, rag, desktop-apps]
readability: 3
audience_notes: >
  Engineers who need to hand a private local AI workspace to non-engineers, or who are comparing
  self-hosted RAG platforms and want to know what the one-click abstraction hides.
---

AnythingLLM is a local-first, MIT-licensed AI workspace from Mintplex Labs that packages RAG workspaces, an agent runtime, and MCP support into a one-click desktop app, with a multi-user Docker image for self-hosting and paid hosted tiers on top.

**AnythingLLM won the local-AI desktop by hiding the machinery (vector database, embeddings, providers) from the user, and that same choice caps it for engineers: it is the app I hand to non-engineers, not the harness I build on.**

## What it is

An Electron desktop app for macOS, Windows, and Linux, plus a Docker image with multi-user management and permissions, a hosted cloud, and an Android mobile app.
Workspaces are the organizing unit: documents go in, retrieval comes out, and the default LanceDB vector database plus built-in embedding model mean most users never see either.
Providers swap freely between local (Ollama, LM Studio, KoboldCPP, or the built-in engine) and cloud (Anthropic, OpenAI, Gemini, Bedrock, OpenRouter, and more).
The agent layer is substantial: built-in skills for SQL, file systems, Gmail, Google Calendar, Outlook, and scheduled jobs, a no-code Agent Flows builder, MCP compatibility on desktop and Docker, and a Community Hub for sharing skills and connectors.
Beta features push it toward an OS-level assistant: AI computer use and live document sync, plus Magic dictation and screen-aware tools in the Pro tier.

## Status

Active and steadily shipped: 67,036 stars and 7,489 forks as of 2026-10-14, created 2023-06-04, 323 open issues and pull requests (298 of them issues) with the last push on 2027-01-01 as of 2027-01-01.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Mintplex-Labs/anything-llm&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Mintplex-Labs/anything-llm&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Mintplex-Labs/anything-llm&type=date&legend=top-left" />
</picture>

v1.21.0 was released 2026-12-11 (custom roles and permissions in multi-user mode beyond the Admin, Manager, and Default set: admins composing their own roles from permission sets such as every-workspace access, member and document management, viewing all chats, managing embeds, and viewing event logs, with risky permissions flagged in the role editor).
v1.20.0 was released 2026-11-17 (the browser extension rebuilt from a document collector into a full sidebar chat with right-click add-context for text and images, backward and forward compatible with full functionality once both server and extension are on 1.20.0), following v1.19.0 on 2026-10-26 (the Docker image gained the desktop's built-in local LLM: AMD's open-source Lemonade server running models through llama.cpp inside the container, GPU passthrough included), v1.18.0 on 2026-10-13 (a fixes train: Kubernetes probes, attachment handling, and an embed-allowlist origin comparison), and v1.17.0 (2026-10-01), and the docs changelog shows an unbroken cadence back through v1.6.x.
The founder Tim Carambat introduced the desktop app on Hacker News in September 2024 (368 points), framing the mission as layperson-accessible private AI, and the thread is a useful record of both praise and the first round of critiques.
The repo's own topics now include computer use and agent harness terms, which tells you the center of gravity has moved from document chat to agents.

## Strengths

- The lowest-friction install in this category: a consumer laptop, one download, and a working private assistant in minutes.
- Provider and vector database swaps happen in settings, not config files, which is the point.
- Agents, flows, MCP, and scheduled jobs live in the same app, so non-engineers get real automation without a terminal.
- MIT-licensed with a genuine multi-user Docker path for teams that outgrow the desktop.

## Cautions

- The launch-thread critiques still rhyme: citation windows rendered garbled content, and Linux installs needed a root-ownership workaround for the sandbox.
- Hiding retrieval machinery means hiding retrieval quality; engineers debugging a RAG pipeline will miss the knobs.
- The Electron stack is heavy compared with the CLI-first runtimes elsewhere in this category.
- Commercialization is increasingly visible: Pro upsells, hosted tiers, and watermark-free documents as a paid perk, which is fair but worth tracking.

## Pricing

Desktop is free and MIT-licensed; the optional Pro subscription removes daily limits on the Magic features (Echo dictation, Beacon, Tab completion) that all have free tiers.
Hosted AnythingLLM Cloud starts at Basic $50/month for a private instance and Pro $99/month with priority resources and a 72-hour support SLA, with Enterprise custom (as of 2026-09-27).
The pricing page served a client-rendered shell to scripted fetches on 2026-12-16, carrying no tier names or prices in its markup; on 2026-12-19 the tiers were back in the page source (Basic $50/month, Pro $99/month, Enterprise custom), so the tiers are re-read current and the browser read the 2026-12-16 read called for is no longer owed. The page walled again on 2026-12-28, serving a 21-byte shell with no tier names, prices, or structured-data prices to scripted fetches, so the tiers stand at their 2026-12-23 reads (Basic $50/month, Pro $99/month, Enterprise custom). On 2026-12-30 the tiers were back in the page source (Basic $50/month, Pro $99/month, Enterprise custom), re-read unchanged.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09 | Cloud Basic, Cloud Pro, Desktop Pro | Baseline as observed: Cloud Basic $50/mo, Cloud Pro $99/mo, Enterprise custom; Desktop free with opt-in Pro add-on. | [anythingllm.com/pricing](https://anythingllm.com/pricing) |

## Compared to

- [Open WebUI](../open-webui/index.md): the maximalist self-hosted web UI with the heavier license; choose AnythingLLM for simplicity and MIT, Open WebUI for administration depth.
- [Eigent](../eigent/index.md): the Apache-2.0 desktop for supervised multi-agent workforces; choose AnythingLLM for single-player polish, Eigent for parallel specialist agents.
- [Hermes](../hermes/index.md): the learning-loop runtime sibling in this category; choose it when the assistant should improve from use rather than serve documents.

## Bottom line

**Recommended as the default way to give non-engineers a private, local, multi-provider AI workspace.**
Not for engineers who want to inspect and tune the retrieval pipeline themselves.
The disagreeable claim I will defend: the layperson focus that made AnythingLLM popular is exactly why engineers should not pick it for themselves, because the abstraction that removes setup also removes control.

## Changes

- 2026-09-27 - Created when the owner's GitHub-stars scan surfaced it.
- 2026-10-07 - Added the Mintplex-Labs/anything-llm star history chart to the Status section.
- 2026-10-14 - Recorded v1.18.0 (released 2026-10-13, a fixes train) on the release line, with refreshed adoption numbers.
- 2026-10-19 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, docs, the Pro overview, the pricing page, the Show HN thread), v1.18.0 (2026-10-13) confirmed still the latest release and the Cloud tiers (Basic $50, Pro $99, Enterprise custom) unchanged.
- 2026-10-28 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the docs site and Pro overview, the pricing page, the Show HN thread), and recorded v1.19.0 (2026-10-26, the Docker image gaining the desktop's built-in local LLM through AMD's Lemonade server and llama.cpp), with the Cloud tiers (Basic $50, Pro $99, Enterprise custom) confirmed unchanged.
- 2026-11-01 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the docs site and Pro overview, the pricing page, the Show HN thread), v1.19.0 (2026-10-26) confirmed still the latest release and the Cloud tiers (Basic $50, Pro $99, Enterprise custom) unchanged, with refreshed adoption numbers.
- 2026-11-11 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the docs site and Pro overview, the pricing page, the Show HN thread via Algolia), v1.19.0 (2026-10-26) confirmed still the latest release, the Cloud tiers (Basic $50, Pro $99, Enterprise custom) unchanged, and the launch thread (368 points), the Magic free-tier commitment, and the docs changelog cadence all intact, with refreshed adoption numbers.
- 2026-11-15 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the docs site and Pro overview, the pricing page, the Show HN thread via Algolia), v1.19.0 (2026-10-26) confirmed still the latest release, the Cloud tiers (Basic $50, Pro $99, Enterprise custom) unchanged, and the launch thread (368 points), the Magic free-tier commitment, and the docs changelog cadence all intact, with refreshed adoption numbers.
- 2026-11-18 - Recorded v1.20.0 (2026-11-17, the browser extension rebuilt into a full sidebar chat with right-click add-context for text and images), with refreshed adoption numbers.
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the docs site and Pro overview, the pricing page, the Show HN thread via the Algolia items API), v1.20.0 (2026-11-17) confirmed still the latest release, the Cloud tiers (Basic $50, Pro $99, Enterprise custom) unchanged, and the launch thread (368 points), the Magic free-tier commitment, the citation and sandbox critiques, and the docs changelog cadence back through v1.6.0 all intact, with refreshed adoption numbers.
- 2026-12-03 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the docs site, the Pro overview, the pricing page, the Show HN thread via the Algolia items API), v1.20.0 (2026-11-17) confirmed still the latest release, the Cloud tiers (Basic $50, Pro $99, Enterprise custom) unchanged, the launch thread (368 points) and the docs changelog cadence back through v1.6.0 intact, and the Pro overview's fetched text carrying no Magic free-tier sentence this run (that commitment not re-read), with the issue figure refreshed.
- 2026-12-04 - Browser read of the Pro overview: the Magic free-tier commitment intact (the Pro features are opt-in, always carry a free-usage tier, need no payment or signup, and whatever is free today stays free).
- 2026-12-08 - Refreshed the open issue count and the last push date (v1.20.0 still the latest release).
- 2026-12-09 - Refreshed the open issue count and the last push date (v1.20.0 still the latest release).
- 2026-12-10 - Rotation re-verification: every cited URL re-fetched live (both API endpoints, the repo, both docs pages, the pricing page, and the Show HN thread via its item URL), v1.20.0 (2026-11-17) confirmed still the latest release, the computer-use and agent-harness repo topics intact, the pricing page re-read with Basic $50 and Pro $99 unchanged and the Android mobile line already recorded in What it is, and the open issue count and push date refreshed.
- 2026-12-11 - Recorded v1.21.0 (2026-12-11: custom roles and permissions in multi-user mode beyond the Admin, Manager, and Default set), with the open issue count and the last push date refreshed.
- 2026-12-12 - Rotation re-verification: every cited URL re-fetched live (both API endpoints, the repo, both docs pages, the pricing page, and the Show HN thread), v1.21.0 (2026-12-11) confirmed still the latest release and the Cloud tiers (Basic $50, Pro $99, Enterprise custom) unchanged in the page source.
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched live (both API endpoints, the repo, both docs pages, the pricing page, and the Show HN thread via the Algolia items API), v1.21.0 (2026-12-11) confirmed still the latest release, the launch thread read live at 368 points, the repo topics still carrying the computer-use and agent-harness terms, the docs changelog cadence intact through v1.21.0, and the Pro overview's free-tier line (Pro simply removes those daily limits) intact; the pricing page now serves a client-rendered shell to scripted fetches (no tier names or prices in the markup, no structured-data prices), so the tiers stand as of their dated reads, with the open issue count and the last push date refreshed.
- 2026-12-17 - Refreshed the open issue count and the last push date (v1.21.0 still the latest release).
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched live (both API endpoints, the repo, the releases API, both docs pages, the pricing page, and the Show HN thread via the Algolia items API at 368 points), v1.21.0 (2026-12-11) confirmed still the latest release, and the Pro overview's free-tier line (Pro simply removes those daily limits) intact; the pricing page served the tiers to scripted fetches again (Basic $50/mo, Pro $99/mo, Enterprise custom in the markup), so the 2026-12-16 client-rendered wall has lifted and the tiers stand re-read unchanged, with the open issue count and the last push date refreshed.

- 2026-12-23 - Rotation re-verification: every cited URL re-fetched live (both API endpoints through the authenticated API after anonymous 403s, the repo, the releases API, both docs pages, the pricing page, and the Show HN thread via the Algolia items API at 368 points), v1.21.0 (2026-12-11) confirmed still the latest release, the Pro overview's free-tier line (Every Magic feature has a generous free tier, and Pro simply removes those daily limits) intact, and the pricing page serving the tiers to scripted fetches again (Basic $50/mo, Pro $99/mo, Enterprise custom in the markup), with the open issue count and the last push date refreshed.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched live (both API endpoints, the repo, the releases API, both docs pages, the pricing page, and the Show HN thread via the Algolia items API, whose points field read null on this read, so the thread's liveness stands for the 368-point figure per the 2026-12-14 null-points pattern), v1.21.0 (2026-12-11) confirmed still the latest release with the topics still carrying the computer-use and agent-harness terms, the Pro overview's free-tier line intact, and the pricing page walled again (a 21-byte shell, no tier names, prices, or structured-data prices), so the tiers stand at their 2026-12-23 reads, with the open issue count refreshed.
- 2026-12-30 - Rotation re-verification: every cited URL re-fetched live (the repo and releases APIs, the repo page with the topics still carrying the computer-use and agent-harness terms, the docs site, the Pro overview with the free-tier line intact, the pricing page, and the Show HN thread via the Algolia items API, re-read live at 368 points), v1.21.0 (2026-12-11) confirmed still the latest release, and the pricing page serving the tiers to scripted fetches again after the 2026-12-28 wall (Basic $50/month, Pro $99/month, Enterprise custom re-read unchanged in the markup), with the open issue count refreshed.

- 2027-01-01 - Refreshed the open issue count and the last push date (v1.21.0 still the latest release).

## See also

- [Open WebUI](../open-webui/index.md) - the feature-maximal self-hosted rival this note's abstraction contrasts with
- [Eigent](../eigent/index.md) - the multi-agent desktop alternative
- [Hermes](../hermes/index.md) - the learning-loop runtime for engineer-facing use
- [LlamaIndex](../../retrieval/llamaindex/index.md) - the RAG framework layer AnythingLLM internalizes

## References

- https://api.github.com/repos/Mintplex-Labs/anything-llm - stars, forks, issues, license, and dates as of 2026-12-30
- https://github.com/Mintplex-Labs/anything-llm - repository and positioning
- https://api.github.com/repos/Mintplex-Labs/anything-llm/releases?per_page=4 - v1.21.0 released 2026-12-11 (custom roles and permissions), following v1.20.0 (2026-11-17, browser-extension sidebar chat), v1.19.0 (2026-10-26, built-in LLM for Docker via Lemonade and llama.cpp), and v1.18.0 (2026-10-13)
- https://docs.anythingllm.com/ - features, agents, MCP compatibility, Docker self-hosting, Community Hub
- https://docs.anythingllm.com/pro/overview - the Pro tier scope and the free-tier commitment
- https://anythingllm.com/pricing - hosted tiers re-read in page source 2026-12-23 (Basic $50/mo, Pro $99/mo, Enterprise custom); it served a client-rendered shell to scripted fetches on 2026-12-16 with the tiers back in the markup since 2026-12-19; it walled again on 2026-12-28 (a 21-byte shell, no tiers or prices in markup); the tiers were back in the markup and re-read unchanged on 2026-12-30
- https://news.ycombinator.com/item?id=41457633 - the Show HN thread (368 points), including the citation and sandbox critiques, fetched via the Algolia items API
