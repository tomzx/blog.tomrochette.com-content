---
title: Void
created: 2026-08-24
updated: 2026-12-11
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, surfaces, ai-editors, open-source, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers who want an open-source AI editor and are checking whether Void is still alive.
  Assumes you know what a VS Code fork is and what BYOK means.
---

Void is the open-source Cursor alternative: an Apache-2.0 VS Code fork with BYOK AI, about 28.8k GitHub stars (28,752) as of 2026-10-16, and a repository that has now been archived.

**Void proved the demand for an open AI editor (948 points on its breakout thread) and then demonstrated the second lesson: in this category, open source does not keep pace with funded velocity.**

## What it is

A VS Code fork with AI features integrated directly: chat, completion, and agent-style edits against your own API keys, with no subscription layer.
**The pitch is ownership: every AI feature runs through keys you hold, and the whole editor is auditable source.**

## Status

**Dead as a maintained project; the repository is archived.**
As of 2026-11-08 the GitHub repository carries the archived (read-only) flag, with the last push landing June 2, 2026 and the last tagged release still v1.3.4 from April 2025, over a year before this verification date.
A December 2025 Show HN appeared titled "after Void slowed down", which is the community recording the same fact independently.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=voideditor/void&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=voideditor/void&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=voideditor/void&type=date&legend=top-left" />
</picture>

## Strengths

- Fully open source under Apache-2.0, the permissive license, not FSL like Crush.
- BYOK with no metering, subscription, or account requirement.
- Still installs and runs for users whose priority is an auditable editor over new features.

## Cautions

- **The stall is the caution**: an AI editor that stops tracking model and harness changes ages faster than a plain editor, because the model side moves monthly, and the archive means no more fixes of any kind are coming from the original repo.
- The product page still offers the beta download, so installs keep working, but there is no roadmap behind them.
- Community energy moved to Zed (open, fast) and OpenChamber (open, sessions-first).

## Pricing

Free and open source; all AI costs are your providers' API bills.
No paid tier exists, as of 2026-09-22.

## Compared to

- [Zed](../zed/index.md): the open editor with velocity; pick it over Void today.
- [Cursor](../cursor/index.md): the closed source fork with the features; Void is the inverse trade.
- [OpenChamber](../openchamber/index.md): open and active, but sessions-first rather than editor-first.

## Bottom line

**Recommended only for engineers who specifically need an Apache-2.0 editor fork and accept frozen features.**
Not for anyone who wants the project's best days ahead of it.

## Changes

- 2026-08-24 - Created in the owner-requested Surfaces expansion, recording proven demand against the stall, with status set to dormant-leaning.
- 2026-09-27 - Re-confirmed the archive, the June 2, 2026 last push, and the v1.3.4 freeze; counts refreshed.
- 2026-10-07 - Added the voideditor/void star history chart to the Status section.
- 2026-10-20 - Rotation re-verification, all cited URLs re-fetched live: the archived flag (last push June 2, 2026), the v1.3.4 release freeze of April 2025, the live product page still offering the beta download, and both threads (the 948-point May 2025 breakout, the 2-point "after Void slowed down" follow-up) stand.
- 2026-10-31 - Rotation re-verification, all cited URLs re-fetched live: the archived flag, the June 2, 2026 last push, the v1.3.4 April 2025 release freeze, the product page still offering the beta download, and both threads stand unchanged.
- 2026-11-08 - Rotation re-verification, all cited URLs re-fetched live: the archived flag, the June 2, 2026 last push, the v1.3.4 April 2025 release freeze, the product page still offering the beta download, and both threads stand unchanged.
- 2026-11-16 - Rotation re-verification, all cited URLs re-fetched live: the archived flag, the June 2, 2026 last push, the v1.3.4 (April 15, 2025) release freeze, the product page still offering the beta download, and both threads (948 points, 2 points) stand unchanged.
- 2026-11-22 - Rotation re-verification, all cited URLs re-fetched live: the archived flag, the June 2, 2026 last push, the v1.3.4 (2025-04-15) release freeze, the product page still offering the download, and both threads (948 points, 2 points) stand unchanged.
- 2026-12-07 - Rotation re-verification, all cited URLs re-fetched live: the archived flag, the June 2, 2026 last push, the v1.3.4 (2025-04-15) release freeze, the product page still offering the download, and both threads (948 points, 2 points) stand unchanged.
- 2026-12-11 - Rotation re-verification, all cited URLs re-fetched live: the archived flag, the June 2, 2026 last push, the v1.3.4 (2025-04-15) release freeze (the tag still marked prerelease, which is why the API exposes no latest release), the product page still offering the download, and both threads (948 points, 2 points) stand unchanged; the dark-theme chart URL's batched 403 cleared to 200 on a solo retry.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the surface layer this note belongs to
- [Zed](../zed/index.md) - the active open alternative
- [ai-tools-i-have-used](../../../ai-tools-i-have-used/index.md) - the pattern of tools stalling as attention moves

## References

- https://voideditor.com/ - product page and download
- https://github.com/voideditor/void - source, about 28.8k stars (as of 2026-10-16), Apache-2.0, archived flag re-fetched 2026-11-22 (still archived, not unarchived, last push 2026-06-02), re-fetched again 2026-12-11 (still archived, last push unchanged)
- https://github.com/voideditor/void/releases - release history ending at v1.3.4 (2025-04-15), re-fetched 2026-11-22, re-fetched again 2026-12-11 (the tag still marked prerelease)
- https://news.ycombinator.com/item?id=43927926 - the 948-point breakout thread, May 2025
- https://news.ycombinator.com/item?id=46274927 - the "after Void slowed down" thread, December 2025
