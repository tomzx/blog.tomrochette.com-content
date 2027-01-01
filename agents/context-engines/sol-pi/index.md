---
title: SoL-Pi
created: 2026-10-13
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, context-engines, context-compression, harness-efficiency]
readability: 3
audience_notes: >
  Engineers running long autonomous research loops on the Pi harness who need the session's token spend to stay flat as the loop scales.
  Assumes you know what a coding harness is and what context compaction costs.
---

SoL-Pi is NVIDIA Research's MIT-licensed extension for the Pi coding harness that packages context-efficiency mechanisms from scaled auto-research loops: Action Fusion, ObservationPack paged recall, an evidence-preserving reducer with verbatim-quote verification, online context compaction, Model Switch (since the 2026-12-17 v2 release) handing a session's execution steps to a cheaper model, and, since 2026-12-25, SoL-Studio linking several skills into one local MCP call.

**Its argument is that harness efficiency is a scaling problem: the mechanisms exist because the team ran auto-research loops long enough to watch token cost grow with loop length, and each one attacks a measured waste site rather than the context window in general.**

## What it is

A standalone TypeScript extension published by NV Labs (with the accompanying paper, arXiv 2609.20519) that installs beside an unmodified Pi harness.
Action Fusion collapses repeated tool sequences into single replayable actions; ObservationPack pages old tool output out of the live window into recallable chunks; the reducer compresses history while preserving verbatim quotes that downstream verification can check; and online compaction rewrites the working context mid-loop instead of at overflow.
SoL-Studio (added 2026-12-25) links skills through a local MCP server for Claude Code, Codex CLI, and Pi so one call runs several, rebuilds and previews the project with one `look()` call after an edit, and ships its own benchmark, CrossSkill-Bench, at 50 tasks.
The project page reports the efficiency results from the paper's auto-research benchmarks, and the harness keeps running ordinary Pi sessions when the extension is off.

## Status

Young and active: 3,479 stars as of 2026-10-18, 313 forks and 98 open issues and pull requests as of 2027-01-01, created 2026-09-02, main newest-committed 2026-12-25 with the SoL-Studio addition after the Voxt Fast 0.4.0 work and the repository restructure (pushed 2026-12-31, the later pushes resolving as star-history branch activity), MIT licensed.
On 2026-11-20 the README news announced **SoL-Pi v2 in development on the `sol-pi-v2-exp` branch**: more robust than v1, fully supporting Codex and Claude Code, and adding Ultra, an agent-swarm mode; **on 2026-12-16 the branch and the separate v2-swarm work merged to main** (pull requests #138 and #136, hours after the 2026-12-16 read still found the branch three commits past the announcement), with the SoL-Pi Swarm import and the Voxt Fast build (rebranded, with license headers and third-party notices) landing in main, and the repository's first release object, voxt-fast-v0.3.0 (published 2026-12-16), shipping **Voxt Fast**, the macOS dictation app whose speech-recognition and text-clean-up engines were optimized with the SoL-Pi v2 Agent Swarm (its source at v2/swarm/examples/voxt-fast, the release notes saying the app is not notarized by Apple); and the README News announced **SoL-Pi v2 released on 2026-12-17** (its project page live at nvlabs.github.io/SoL-Pi/v2, fetched 2026-12-18), with **Model Switch** joining the mechanism set (the execution steps of a session handed to a cheaper model, for Pi, Codex CLI, and Claude Code, at 26 percent lower API cost on EdgeBench within one point of the frontier model alone) and the v2 section carrying install commands from the restructured repository. The releases feed then answered with the repository's second release object, voxt-fast-v0.4.0 (published 2026-12-18 09:49 UTC, hours after that day's read), shipping lighter models for Macs with less than 24 GB of memory (new installs take Qwen3-ASR 0.6B and Qwen3.5-2B at about 2.4 GB loaded against the standard pair's 5.8 GB), a Settings picker listing all four models with the recommended pair marked, and updates keeping existing models (release notes fetched 2026-12-19); the sol-pi-v2-exp compare read even with main at the 2026-12-19 check.
The 2026-12-25 SoL-Studio addition then carried the README's 2026-12-24 news figures, vendor-run like the rest of the project's claims: against native tools SoL-Studio raised the pass rate by 6.1 percent while cutting model costs by 26.5 percent and average completion time by 19.8 percent.
On 2026-10-14 the repository gained an official SoL-Pi skill packaging a Claude Code and Codex hand-off, with a News section of visual examples; it hands the ideas to other agents' sessions rather than porting the mechanisms off Pi.
**The attention record is thin for the star count: three small Hacker News posts in September 2026 (3, 2, and 2 points) plus a 1-point October Show HN for a third-party harness that applies the method, so the stars ride the NV Labs name and the awesome-list circuit rather than debate.**
It extends unmodified Pi rather than forking it, which distinguishes it from the rejected third-Pi-derivative family in the harnesses category.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=NVlabs/SoL-Pi&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=NVlabs/SoL-Pi&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=NVlabs/SoL-Pi&type=date&legend=top-left" />
</picture>

## Strengths

- The mechanisms target measured waste sites (repeated actions, cold tool output, lossy summaries, overflow-time compaction), so each has a reason to exist independent of the paper.
- Verbatim-quote verification on the reducer is the right candor mechanism: compression that claims to preserve evidence can be checked against the quotes it kept.
- It extends Pi without forking it, so Pi upstream improvements keep flowing to its users.
- NVIDIA Research provenance with a paper, a project page, and reproducible benchmark claims.
- MIT and standalone, so the mechanisms are readable as a design menu even for teams on other harnesses.

## Cautions

- Harness coverage widened but stays named: v2's Model Switch runs on Pi, Codex CLI, and Claude Code per the release news, while Action Fusion, ObservationPack, the reducer, and compaction remain implemented against Pi, so teams on other harnesses still get ideas, not code.
- Young (created 2026-09-02) with 97 open issues already as of 2026-12-11, so the extension surface is still settling.
- The efficiency claims come from the authors' own auto-research benchmarks, reproduced by nobody independent yet, and the HN footprint is three small posts plus one third-party adopter's Show HN.
- Compaction and paging change what the model sees, so behavior differences are possible even when token counts improve.
- The paper's loops are research workflows; ordinary feature work may never hit the loop lengths where the wins appear.

## Pricing

Free and open source under MIT.
No hosted tier and no paid plan; the cost is the Pi harness you already run.

## Compared to

- [LLMLingua](../llmlingua/index.md): Microsoft's prompt-compression line compresses text for any LLM call; SoL-Pi's mechanisms are structural (fusion, paging, verified reduction) and live inside one harness's loop.
- [Headroom](../headroom/index.md): the reversible compress-then-retrieve layer for tool output in general (receipts are Entroly's design, not Headroom's); SoL-Pi is narrower (Pi only) but adds the verified-reducer idea Headroom lacks.
- [qmd](../qmd/index.md): the session-search tool that answers from archives after the fact; SoL-Pi keeps the live window small during the loop instead.

## Bottom line

**Recommended for Pi users running long autonomous loops who want token cost flat in loop length without losing verifiable evidence.**
Not for other harnesses (port the ideas instead), or for teams needing independently reproduced efficiency numbers before adopting an extension this young.

## Changes

- 2026-10-13 - Created.
- 2026-10-13 - Corrected the chart markup: the light-scheme source and the img fallback now point at the un-themed chart URL, matching the section convention (only the dark source carries the theme parameter).
- 2026-10-18 - Recorded the official SoL-Pi skill for Claude Code and Codex hand-off (added 2026-10-14 with the News section of visual examples) and refreshed the activity figures.
- 2026-10-26 - Full rotation re-verification: every cited URL re-fetched (repository, paper abstract, NVIDIA project page, the Pi harness repo, and the HN footprint search all intact, the four-mechanism structure and EdgeBench claims unchanged); pushes since 2026-10-18 resolved as non-default-branch activity, so the note stands.
- 2026-11-05 - Full rotation re-verification: every cited URL re-fetched (repository, paper abstract, NVIDIA project page, the Pi harness repo, and the HN footprint search all intact, the four-mechanism structure and benchmark claims unchanged); the 2026-11-05 push resolved as non-default-branch activity with main quiet since 2026-10-18, so the note stands; activity counts refreshed to 2026-11-05.
- 2026-11-13 - Full rotation re-verification: every cited URL re-fetched and intact (repository, paper abstract, NVIDIA project page, the Pi harness repo, and the HN footprint search, the three small SoL-Pi posts unchanged and the four-mechanism structure and benchmark claims unchanged); the 2026-11-13 push again resolved as non-default-branch activity with main quiet since 2026-10-18, so the note stands; activity counts refreshed to 2026-11-13.
- 2026-11-19 - Full rotation re-verification: every cited URL re-fetched and intact (repository, paper abstract, NVIDIA project page, the Pi harness repo, and the HN footprint search, the four-mechanism structure and benchmark claims unchanged); the 2026-11-19 push again resolved as non-default-branch activity with main quiet since 2026-10-18; the HN footprint grew to four small posts (3, 2, 2, and 1 points); forks and open issues refreshed (303 and 91).
- 2026-11-20 - Recorded the README news announcing SoL-Pi v2 in development on the sol-pi-v2-exp branch (more robust than v1, full Codex and Claude Code support, the Ultra agent-swarm mode; branch verified to exist), the first main-branch commit since 2026-10-18; the Pi-only caution softened to name the announced v2 support as unreleased branch work; the activity date refreshed to the 2026-11-20 push.
- 2026-11-24 - Full rotation re-verification: every cited URL re-fetched and intact (the repository, the README's v2 news and four-mechanism table, the paper abstract, the NVIDIA project page, the Pi harness repository, and the HN search); the 2026-11-23 pushed signal resolved as off-main activity with main newest-committed 2026-11-20, and the sol-pi-v2-exp branch still ends at the 2026-11-20 announcement with no v2 release; corrected the Headroom descriptions in Compared to and See also (Headroom is the reversible compress-then-retrieve layer; receipts are Entroly's design), the HN count (three SoL-Pi posts plus a 1-point third-party harness Show HN that applies the method, not four SoL-Pi posts), the HN reference URL to the Algolia API query that grounds it, and the rotted month-old age phrase in Bottom line; forks and open issues refreshed (304 and 96).
- 2026-12-05 - Full rotation re-verification: every cited URL re-fetched and intact (the repository, the README's v2 news and four-mechanism table, the paper abstract, the NVIDIA project page, the Pi harness repository, and the HN search, the three SoL-Pi posts plus the 1-point Grist Show HN unchanged); corrected the v2 branch claim, since sol-pi-v2-exp has moved past the 2026-11-20 announcement merged to main with three later commits adding the Pi extension with Codex and Claude Code proxies (2026-11-24), review fixes (2026-11-25), and a package merge (2026-11-28), still with no v2 release; the 2026-12-05 pushed signal resolved as chart updates on a star-history branch with main newest-committed 2026-11-20; forks and open issues refreshed (306 and 97).
- 2026-12-11 - Full rotation re-verification: every cited URL re-fetched and intact (the repository, the README's v2 news and four-mechanism table, the paper abstract, the NVIDIA project page, the Pi harness repository, and the HN search, the three SoL-Pi posts plus the 1-point Grist Show HN unchanged); the compare re-read through the authenticated API with sol-pi-v2-exp still carrying the same three commits past the announcement and no v2 release; the 2026-12-11 pushed signal resolved as chart updates on the star-history branch with main newest-committed 2026-11-20; forks and open issues unchanged (306 and 97).
- 2026-12-16 - The pushed signal resolved as chart updates on the star-history branch again (main newest-committed 2026-11-20 and sol-pi-v2-exp still three commits past the announcement, compare checked 2026-12-16); forks and open issues refreshed (305 and 97).
- 2026-12-17 - Corrected the v2 branch claim (the sol-pi-v2-exp branch and the v2-swarm work merged to main on 2026-12-16, pull requests #138 and #136, hours after the same-day read still found the branch three commits past the announcement) and caught the repository's first release, voxt-fast-v0.3.0 (published 2026-12-16 16:53 UTC), shipping Voxt Fast, the macOS dictation app whose speech-recognition and text-clean-up engines were optimized with the SoL-Pi v2 Agent Swarm; main newest-committed 2026-12-16 and pushed refreshed to 2026-12-17; forks and open issues refreshed (307 and 97).
- 2026-12-18 - Recorded the README News announcing SoL-Pi v2 released (2026-12-17, the v2 project page live: Agent Swarm's coordinator running up to 20 parallel workers and Model Switch handing a session's execution steps to a cheaper model for Pi, Codex CLI, and Claude Code, 26 percent lower API cost on EdgeBench), the definition's mechanism set moving from four to five, and the Pi-only caution rewritten for the released v2 coverage; recorded the 2026-12-17 docs-and-layout round (the README's v2 release news and section with paths and install commands, #141; the repository restructured with v2 under src/ and Voxt Fast under examples/ beside a new install.sh, #139; the Voxt Fast one-command install guidance), main newest-committed 2026-12-17 and the 2026-12-18 push reading as off-main activity; forks and open issues and pull requests refreshed (308 and 97).
- 2026-12-19 - Caught the repository's second release, voxt-fast-v0.4.0 (published 2026-12-18 09:49 UTC, hours after the same-day read): lighter models for Macs with less than 24 GB of memory (new installs take Qwen3-ASR 0.6B and Qwen3.5-2B at about 2.4 GB loaded against the standard pair's 5.8 GB), a Settings picker listing all four models, and updates keeping existing models; the sol-pi-v2-exp compare read even with main; pushed refreshed to 2026-12-19 with main newest-committed 2026-12-18 and forks and open issues and pull requests refreshed (307 and 96), recorded as-is on the falls.
- 2026-12-23 - The 2026-12-23 pushed signal resolved as off-main activity: main's commits feed read empty above the recorded 2026-12-19 origin-guard merge (#1050) and the sol-pi-v2-exp compare read even with no branch commits (ahead 0, thirteen behind main's tip), with no release since voxt-fast-v0.4.0; pushed refreshed to 2026-12-23 and forks and open issues and pull requests refreshed (308 and 97).
- 2026-12-25 - The 2026-12-25 pushed signal resolved as star-history branch activity (the events feed naming refs/heads/star-history pushes), main's commits feed empty above the recorded state and the sol-pi-v2-exp compare still even with no branch commits, with no release since voxt-fast-v0.4.0; pushed refreshed to 2026-12-25 and forks and open issues and pull requests refreshed (308 and 97).
- 2026-12-26 - Caught the 2026-12-25 SoL-Studio addition the same-day feed check missed (the sol-studio branch work landing on main as #145 at 11:37 UTC, hours after the check): the README's 2026-12-24 news introducing SoL-Studio, which links skills through a local MCP server for Claude Code, Codex CLI, and Pi so one call runs several, with one `look()` call rebuilding and previewing after an edit and the 50-task CrossSkill-Bench beside it, the README claiming 6.1 percent higher pass rate, 26.5 percent lower model cost, and 19.8 percent faster average completion against native tools; the definition, What it is, and Status updated; forks and open issues and pull requests refreshed (308 and 96), the later 2026-12-25 and 2026-12-26 pushes resolving as star-history branch activity.
- 2026-12-27 - The 2026-12-27 pushed signal resolved as star-history branch activity (the events feed naming refs/heads/star-history), main's commits feed empty above the recorded state and the sol-pi-v2-exp compare reading the branch merged (0 ahead, 14 behind main's tip, was 13), with no release since voxt-fast-v0.4.0; pushed refreshed to 2026-12-27 and forks and open issues and pull requests refreshed (308 and 96).
- 2026-12-31 - Full rotation re-verification: every cited URL re-fetched and intact (the repository, the README with the SoL-Studio news, the v2 section, and the v1 mechanism structure unchanged, the v2 project page, the paper abstract, the NVIDIA project page, the Pi harness repo, and the HN search); the 2026-12-31 push resolved as star-history branch activity with main's commits feed empty above the recorded state, the sol-pi-v2-exp compare reading 0 ahead and 14 behind main's tip (unchanged from the 2026-12-27 check), and no release since voxt-fast-v0.4.0; forks and open issues and pull requests refreshed (313 and 98).
- 2027-01-01 - The 2027-01-01 pushed signal resolved as off-main branch activity with main's commits feed empty above the recorded 2026-12-25 state and no release since voxt-fast-v0.4.0 (feed and events re-checked); forks and open issues and pull requests unchanged (313 and 98), as of 2027-01-01.

## See also

- [Context Engines Feature Matrix](../context-engines-feature-matrix/index.md) - the category comparison this note joins
- [LLMLingua](../llmlingua/index.md) - the harness-agnostic compression line
- [Headroom](../headroom/index.md) - the reversible compress-then-retrieve tool-output compressor
- [qmd](../qmd/index.md) - the session-archive search counterpart
- [Pi](../../harnesses/pi/index.md) - the harness this extension builds on

## References

- https://github.com/NVlabs/SoL-Pi - repository, MIT license, stars, forks, push activity, and the mechanism structure as of 2026-12-31
- https://raw.githubusercontent.com/NVlabs/SoL-Pi/main/README.md - the README news carrying the 2026-11-20 SoL-Pi v2 announcement (v2 on the sol-pi-v2-exp branch, Codex and Claude Code support, Ultra) and the four-mechanism table (re-fetched 2026-12-11)
- https://raw.githubusercontent.com/NVlabs/SoL-Pi/main/README.md - the README News announcing SoL-Pi v2 released on 2026-12-17 with the Model Switch and Agent Swarm figures (fetched 2026-12-18)
- https://raw.githubusercontent.com/NVlabs/SoL-Pi/main/README.md - the README News introducing SoL-Studio (2026-12-24) with the 6.1, 26.5, and 19.8 percent figures, the SoL-Studio section, and the CrossSkill-Bench task count (fetched 2026-12-26)
- https://nvlabs.github.io/SoL-Pi/v2/ - the v2 project page: Agent Swarm and Model Switch for efficient long-horizon agents (fetched 2026-12-18)
- https://api.github.com/repos/NVlabs/SoL-Pi/commits?since=2026-12-17T00:00:00Z - the 2026-12-17 README news and repository-restructure commits (#141, #139) (fetched 2026-12-18)
- https://api.github.com/repos/NVlabs/SoL-Pi/compare/main...sol-pi-v2-exp - the v2 branch's three commits not on main (the 2026-11-24 Pi extension with Codex and Claude Code proxies, the 2026-11-25 review fixes, the 2026-11-28 package merge), with no v2 release (re-fetched 2026-12-31 through the authenticated API, the branch reading 0 ahead and 14 behind, unchanged)
- https://arxiv.org/abs/2609.20519 - the paper grounding the four mechanisms and the auto-research benchmark claims (re-fetched 2026-12-05)
- https://nvlabs.github.io/SoL-Pi/ - the NVIDIA project page with the reported efficiency results
- https://github.com/earendil-works/pi - the Pi harness SoL-Pi extends without forking
- https://hn.algolia.com/api/v1/search?query=SoL-Pi&tags=story - the thin community footprint: three small SoL-Pi posts (3, 2, and 2 points, September 2026) plus a 1-point October 2026 Show HN for the Grist harness, a third-party adopter of the method (query re-checked 2026-12-11)
