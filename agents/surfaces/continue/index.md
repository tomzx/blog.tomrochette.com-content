---
title: Continue
created: 2026-08-26
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3, llm=glm-5.3-flash, surfaces, ai-editors, open-source, byok]
readability: 3
audience_notes: >
  Engineers who used or evaluated Continue as an open-source Copilot alternative, and anyone studying how the extension-generation assistants ended.
  Assumes you know what a VS Code or JetBrains extension is and what BYOK means.
---

Continue was an Apache-2.0 open-source coding agent shipped as a VS Code extension, a JetBrains plugin, and a CLI; Cursor acquired it in June 2026 and the repository is now read-only with final 2.0.0 and 2.1.0 releases.

**Its acquisition is the strongest evidence yet that a standalone open-source "Copilot alternative" extension was never a durable business, only a feature waiting to be absorbed, and Cursor bought the team, not the product.**

## What it is

**One config-driven agent across three surfaces**: the VS Code extension (4,661,488 marketplace installs as of 2026-12-05), a JetBrains plugin, and a CLI, all configured through YAML with rules, MCP servers, and any model provider you point it at.
Local models were a first-class path, with official guides for [Ollama](https://docs.continue.dev/guides/ollama-guide) and for running fully offline.
The final 2.x releases (2.0.0 and 2.1.0, both tagged 2026-06-19) removed anonymous telemetry and pulled out authentication entirely, leaving a self-hostable codebase with no account anywhere.

## Status

Dead as an independent, by acquisition.
The [homepage](https://www.continue.dev/) reads "Continue has been acquired by Cursor" (title "Continue (acquired by Cursor)"), announced 2026-06-15 (the [HN thread](https://news.ycombinator.com/item?id=48548758) dates it).
The README states the repository "is no longer actively maintained and is read-only for all users", a notice that still stands even though the repo API recorded metadata pushes as recently as December 2026.
As of 2026-10-16 the repo shows about 36.2k stars (36,230) and 5.5k forks (5,479), the docs remain online, and the marketplace extension still installs at a 3.2 average rating (as of 2026-10-27) with the install counter at 4,661,488 as of 2026-12-05.
The frozen docs' feature list is the as-they-were surface record: Agent, Chat, Edit, and Autocomplete modes plus the Continue CLI, with rules managed in `.continue/rules`, no AGENTS.md support documented, and no cloud-agent, session-grid, scheduled-work, or mobile-remote surface anywhere in them.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=continuedev/continue&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=continuedev/continue&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=continuedev/continue&type=date&legend=top-left" />
</picture>

**A 2026-08-22 Ask HN titled "Continue coding agent is dead. Alternatives?" ([4 points](https://news.ycombinator.com/item?id=49398366)) is a fittingly quiet funeral for a tool with four million installs.**

## Strengths

- The only open-source assistant that spanned VS Code, JetBrains, and the terminal from one configuration.
- Genuinely provider-neutral: BYOK to any API, local models via Ollama, or fully offline.
- Its documentation set (custom code RAG, codebase awareness) remains some of the best practitioner writing on retrieval for coding agents, which is why this section still cites it.
- The final release stripped telemetry and auth, a cleaner end state than most sunsets leave behind.

## Cautions

- Unmaintained: no security fixes are coming, and the FAQ on the homepage is the whole support story.
- The 3.2 marketplace rating suggests the late-life quality drift that precedes most acquisitions.
- The docs are frozen but live, so every claim they ground is a snapshot, not a promise.
- New setups have no reason to start here; the acquisition FAQ points nowhere but Cursor.

## Pricing

Was free and open source with paid hub tiers earlier in its life.
Nothing is for sale anymore; the final 2.1.0 release needs no account or subscription for anything.

## Compared to

- [Cline](../../harnesses/cline/index.md): the extension-generation survivor that kept shipping instead of selling; the default open-source choice today.
- [VS Code + Copilot](../vscode-copilot/index.md): the incumbent Continue was built to undercut, now hosting rival agents as extensions itself.
- [Roo Code](../roo-code/index.md): the other 2026 death from the same extension generation, by pivot instead of acquisition.

## Bottom line

**Recommended as a codebase to read and fork, not a tool to adopt.**
I would not start a new project on it, but its docs and final release are a clean grave worth studying.
For the workflow it pioneered, use Cline or an ACP-speaking host.

## Changes

- 2026-08-26 - Created with the Cursor acquisition, read-only README, and funeral thread recorded, correcting the earlier active reading.
- 2026-09-04 - Corrected the final release to 2.1.0-vscode, both releases tagged 2026-06-19, where the note said 2.0.0.
- 2026-09-24 - Refreshed the marketplace install count to 4,217,213 and the average rating to 3.3, both counters still ticking on the read-only project.
- 2026-10-03 - Refreshed the install counter to 4,269,878 and corrected the average rating back to 3.3, where the Status and Cautions lines had drifted to 3.2.
- 2026-10-07 - Added the continuedev/continue star history chart to the Status section.
- 2026-10-19 - Rotation re-verification, all cited URLs re-fetched live: the acquisition notice, the read-only README, the frozen docs, and both funeral threads stand; the marketplace counter refreshed to 4,376,917 installs.
- 2026-10-27 - Rotation re-verification, all cited URLs re-fetched live: the acquisition notice, the read-only README, the Ollama guide, and both funeral threads stand; the marketplace counter refreshed to 4,435,025 installs with the 3.2 average rating confirmed as the live reading (the 2026-10-12 dating is gone).
- 2026-11-06 - Rotation re-verification, all cited URLs re-fetched live: the acquisition notice, the read-only README (the repository not archived, metadata pushes continuing into November), the repo API, the Ollama guide, and both funeral threads (13 points and 4 points) stand; the marketplace counter refreshed to 4,506,952 installs, with the average-rating figure not re-readable in this run's fetch, so the 3.2 reading stands dated 2026-10-27.
- 2026-11-14 - Rotation re-verification, all cited URLs re-fetched live: the acquisition notice, the read-only README (Apache-2.0 through 2026, repository not archived, metadata pushes continuing November 13), the repo API, the Ollama guide, and both funeral threads (13 points and 4 points) stand; the marketplace counter refreshed to 4,556,963 installs, with the average rating again not re-readable in the fetch, so the 3.2 reading stands dated 2026-10-27.
- 2026-11-16 - Out-of-rotation re-verification after the matrix alignment check found the Continue column carrying cells the note did not support: grounded the as-they-were surface record against the frozen docs index and rules page fetched this run (Agent, Chat, Edit, Autocomplete, CLI; rules in `.continue/rules`; no cloud, session-grid, scheduled-work, or mobile-remote surface documented), and refreshed the marketplace counter to 4,566,614 installs (rating not re-readable in the fetch, the 3.2 reading stands dated 2026-10-27).
- 2026-11-19 - Volatile re-verification on the pushed signal, metadata-only: the repository pushed November 18 with the read-only notice and Apache-2.0 license field standing, no product movement.
- 2026-11-22 - Volatile re-verification on the pushed signal, metadata-only: pushed_at reads 2026-11-20 while the default branch's latest commit sits at 2026-07-21, so the read-only notice and Apache-2.0 field stand with no product movement.
- 2026-11-29 - Volatile re-verification on the pushed signal, metadata-only: pushed_at reads 2026-11-28 while the default branch's latest commit still sits at 2026-07-21, so the read-only notice and Apache-2.0 field stand with no product movement.
- 2026-12-04 - Volatile re-verification on the pushed signal, metadata-only: pushed_at reads 2026-12-03 while the default branch's latest commit still sits at 2026-07-21, so the read-only notice and Apache-2.0 field stand with no product movement.
- 2026-12-05 - Rotation re-verification with every cited URL answering live: the homepage still reads "Continue was acquired by Cursor", the README notice that the repository is no longer actively maintained and is read-only still stands, and the acquisition thread still reads 10 points; the marketplace counter refreshed to 4,661,488 installs on the item page (the gallery API reading 4,660,467 with a 3.14 average over 199 ratings and 2.1.0 of June 19 the last publish); pushed_at reads December 3, 2026 while the default branch's latest commit still sits at 2026-07-21, so the dead record stands.
- 2026-12-09 - Volatile re-verification on the pushed signal: pushed_at reads December 8, 2026 while the default branch's latest commit still sits at 2026-07-21, so the dead record stands.
- 2026-12-12 - Rotation re-verification, all cited URLs re-fetched live: the acquisition notice, the read-only repository (pushed_at reading December 9, 2026, metadata pushes continuing, Apache-2.0 field live, not archived), the frozen docs, and both threads stand, the acquisition thread up to 13 points and the funeral thread at 4 points; the marketplace counter refreshed to 4,691,175 installs with the gallery API again reading a 3.14 average over 199 ratings, so the 3.2 rating stands dated 2026-10-27; the dead record stands.
- 2026-12-19 - Rotation re-verification, all cited URLs re-fetched live: the acquisition notice, the frozen docs index, and the marketplace listing stand, the repository pushed_at still December 9 with no release above v2.0.0-vscode, and both threads re-read at 13 and 4 points; the dead record stands.

- 2026-12-22 - Volatile re-verification on the pushed signal: the repository pushed December 20, 2026 with the read-only acquisition notice and the Apache-2.0 license field standing, no release above the June 2026 tags.
- 2026-12-28 - Rotation re-verification with every cited URL re-fetched live: the acquisition notice stands with its title reading "Continue (acquired by Cursor)", the read-only README notice and the Apache-2.0 license field stand with pushed_at reading December 28, 2026 (metadata pushes continuing, not archived, the default branch's latest commit still 2026-07-21), the frozen docs and the Ollama guide stand, both threads re-read at 13 and 4 points, no release above the June 2026 tags, and the marketplace counter refreshed to 4,760,565 installs.

- 2027-01-01 - Volatile re-verification on the pushed signal: the repository pushed January 1, 2027 (metadata pushes continuing, not archived), the release tags unchanged.

## See also

- [Cline](../../harnesses/cline/index.md) - the surviving line of the extension generation
- [Roo Code](../roo-code/index.md) - the pivot death that completed the pattern
- [Semantic code search](../../retrieval/semantic-code-search/index.md) - grounded in Continue's retrieval decisions
- [Tree-sitter chunking](../../retrieval/tree-sitter-chunking/index.md) - its code RAG guide still ranks the strategies

## References

- https://www.continue.dev/ - the acquisition notice and FAQ, re-fetched 2026-12-19 with the notice standing, re-fetched 2026-12-28 with the title reading "Continue (acquired by Cursor)" and the description "Continue has been acquired by Cursor."
- https://github.com/continuedev/continue - README: read-only, final 2.1.0, telemetry and auth removed
- https://api.github.com/repos/continuedev/continue - stars, forks, last push date as of 2026-10-16, re-fetched 2026-11-01 with the push date now November 1, 2026 and the notice standing, re-fetched again 2026-11-14 (pushed November 13, not archived, Apache-2.0 license field live), re-fetched again 2026-11-19 (pushed November 18, not archived, Apache-2.0 live, the read-only notice standing), re-fetched again 2026-11-29 (pushed November 28, not archived, the default branch's latest commit still 2026-07-21), re-fetched again 2026-12-12 (pushed December 9, not archived, Apache-2.0 live), re-fetched 2026-12-19 (pushed still December 9, not archived, Apache-2.0 live), re-fetched 2026-12-28 (pushed December 28, not archived, Apache-2.0 live, latest commit still 2026-07-21)
- https://news.ycombinator.com/item?id=48548758 - the June 15, 2026 acquisition thread, re-verified 2026-10-16, re-read 2026-12-12 at 13 points, re-read 2026-12-19 at 13 points
- https://news.ycombinator.com/item?id=49398366 - the August 2026 "dead, alternatives?" thread, re-verified 2026-10-16, re-read 2026-12-12 at 4 points, re-read 2026-12-19 at 4 points
- https://docs.continue.dev/guides/ollama-guide - the local-model path, still live, re-verified 2026-12-05
- https://docs.continue.dev/ - the frozen docs index: the as-they-were surface record (Agent, Chat, Edit, Autocomplete modes, the Continue CLI), re-verified 2026-12-05, re-verified 2026-12-19
- https://docs.continue.dev/customize/rules - the rules system: rules managed in `.continue/rules`, with no AGENTS.md support documented, re-verified 2026-12-05
- https://marketplace.visualstudio.com/items?itemName=Continue.continue - install count and rating, as of 2026-12-28 (4,760,565 installs; the 3.2 average rating stands dated 2026-10-27)
