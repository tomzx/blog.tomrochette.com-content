---
title: px0
created: 2026-10-11
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, surfaces, code-review, browser-ide, go, open-source]
readability: 3
audience_notes: >
  Engineers whose day is mostly reading and reviewing what coding agents produce, deciding whether a browser review console can replace a full IDE.
  Assumes you know what a merge-base diff and a language server are.
---

px0 is Arpit Bhayani's MIT-licensed review workbench and speed-first IDE for AI-generated code: one static Go binary serving instant browsing and search, GitHub pull request review, quick in-place edits, and handoff to local coding harnesses over plain HTTP.

**Its bet is still the inverted IDE: the heavy authoring happens in the terminal harness, so the browser's remaining job is reading, diffing, approving, and now quick fixes, done at sub-millisecond start and a fraction of the heavyweight suite's memory.**

## What it is

A single static Go binary, MIT-licensed by Arpit Bhayani, serving a browser UI that renders your working tree or a pull request from four git hosts.
Reviewing is the core loop: a pull request URL opens scoped merge-base diffs with inline comments and approvals, with quick in-place edits beside it.
Agent integration works through handoff rather than hosting: edits dispatch to the coding-agent CLIs you already run.
A remote-first mode serves the same interface from any VM, container, or CI runner.

## Status

**Active.**
Pushed 2026-12-13.
Latest release v0.1.21, published 2026-11-06.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=px0-ai/px0&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=px0-ai/px0&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=px0-ai/px0&type=date&legend=top-left" />
</picture>

## Strengths

- **Review is the product, not a panel: PR URLs open scoped merge-base diffs in milliseconds, comments draft inline, and fixes dispatch to your own harness with live reload, closing the loop without opening an IDE.**
- The performance discipline is measured, not vibed: benchmark scripts ship in the repo, and the memory accounting separates the 20 to 30 MB Go daemon from the browser tab's 80 to 150 MB, with idle memory returned to the kernel after 15 seconds.
- Remote-first without remote daemons: one static binary over HTTP on any box, sandboxed by architecture (traversal guards, origin checks, tunnel-hostname edit refusal).
- MIT end to end, review-first by default, no telemetry: the trust surface is auditable in an afternoon.

## Cautions

- **Independent validation is absent: one 7-point Show HN with no comments, no third-party review found this run, and self-run benchmark scripts as the only performance evidence.**
- v0.1.x at several releases per week is churn as the maintenance plan, and the editing model stays review-centered: in-place quick edits arrived with v0.1.17, but sustained authoring still belongs to the harness you dispatch to, not this editor.
- MCP and AGENTS.md support are undocumented anywhere this run could find, so harness-adjacent conventions stay outside the tool.
- The handoff list splits across sources (seven harnesses in the README, four on the site), and Codex is absent from the site's supported list, a gap for Codex-centric teams.
- One maintainer carries the whole stack, server, web UI, and the in-repo internals docs.

## Pricing

Free and open source under MIT, no account and no paid tier found as of 2026-10-11.
The design-partner program is a sales motion, not a price list, so no price history applies.

## Compared to

- [Whiteboard](../whiteboard/index.md): the other review-first surface; Whiteboard is a canvas the agent draws its work onto, px0 renders the codebase itself for review.
- [VS Code + Copilot](../vscode-copilot/index.md): the heavyweight default px0 benchmarks itself against; keep VS Code for extension breadth and general editing, pick px0 when the loop is read, diff, approve, dispatch.
- [OpenChamber](../../agentic-development-environments/openchamber/index.md): the session cockpit for driving agents; OpenChamber supervises the runs, px0 supervises the code those runs produce.

## Bottom line

**Recommended for engineers whose day is reviewing agent output across many repositories and remote boxes, who want it in a browser tab at trivial cost, and can accept v0.1.x with self-run benchmarks as the entire evidence file.**
Not for general-purpose editing, and not for teams that need independent validation before a review gate becomes habit.
My disagreeable claim: review, not authoring, is the editor's remaining job in the agent era, and px0's whole existence argues the editor wars were always review wars wearing an editor costume.

## Changes

- 2026-10-11 - Created after the evaluation-review resolution routed the px0-ai/px0 candidate here as surfaces-kind, with the zero-coverage footprint recorded as the governing caution.
- 2026-10-18 - Recorded v0.1.17 (October 18, the LSP client-lifecycle hardening, a committed-changes diff view, and the status-bar flicker fix) as the new latest release.
- 2026-10-20 - Recorded v0.1.18 (October 19, intra-line diff character highlighting with insertion carets, from the first outside pull request) as the new latest release.
- 2026-10-22 - Recorded v0.1.19 (October 20) and v0.1.20 (October 21), patch releases whose notes carry no written changelog, as the new latest releases.
- 2026-11-01 - Rotation re-verification, all cited URLs re-fetched live: corrected the handoff list to the README's current seven harnesses (Claude Code, Cursor Agent, Antigravity, OpenCode, Codex, Aider, Goose), where the note carried eight including Gemini CLI, recorded the README's pull-request review expanding past GitHub to GitLab, Gitea/Forgejo, and Bitbucket Cloud, corrected the v0.1.19 and v0.1.20 release notes, which the API shows carrying written sections (the review-bar relocation and one-click Rebase with AI, and single-hunk staging in the diff viewer) where the note said changelog links only, and recorded the train paused at v0.1.20 despite pushes through October 29; the Show HN thread still reads 7 points and 0 comments.
- 2026-11-07 - Volatile re-verification on the released signal, recorded v0.1.21 (November 6, the release entry carrying only a compare link, no written changelog) resuming the train above v0.1.19 and v0.1.20 after the pause.
- 2026-11-15 - Rotation re-verification, all five cited URLs re-fetched live: the repository (pushed November 6, not archived), v0.1.21 as latest release, and the 7-point zero-comment Show HN stand; recorded the site-wide repositioning from read-only IDE to review workbench and speed-first IDE, with quick in-place edits (v0.1.17's in-browser editing) now first-class, the review workbench launchpad and unpushed-commit review in the README, and Codeberg listed in the PR usage examples.
- 2026-11-21 - Rotation re-verification, all five cited URLs re-fetched live: the repository (pushed November 6, not archived), v0.1.21 still the latest release with the train paused seventeen days, the seven-harness dispatch list and the review-workbench launchpad standing in the README, the site still pitching the review workbench and speed-first IDE (its GitHub badge now displaying 1.7k), and the Show HN thread at 7 points and 0 comments.
- 2026-12-02 - Rotation re-verification, all five cited URLs re-fetched live: the repository pushed December 2, 2026 (MIT, not archived), v0.1.21 (November 6) still the latest release with the train paused twenty-six days.
- 2026-12-09 - Rotation re-verification, all cited URLs re-fetched live: the repository unchanged (still pushed December 2, not archived), v0.1.21 still the newest release, and px0.ai still pitching the review workbench and speed-first IDE for AI-generated code at v0.1.21, so the record stands unchanged.
- 2026-12-12 - Rotation re-verification, all cited URLs re-fetched live: the repository now reads pushed December 9, 2026 (MIT, not archived), a metadata push after the December 2 record, with v0.1.21 (November 6) still the latest release and the train paused thirty-six days; the Show HN thread still reads 7 points.
- 2026-12-17 - Volatile re-verification on the pushed signal: the repository pushed December 13, 2026 (MIT, not archived), v0.1.21 (November 6) still the latest release.
- 2026-12-22 - Rotation re-verification, every cited URL re-fetched live: the repository still pushed December 13 (MIT, not archived), v0.1.21 (November 6) still the newest release, and px0.ai still pitching the speed-first review workbench with the v0.1.21 banner, the no-paid-tier pricing record standing.
- 2026-12-29 - Rotation re-verification, every cited URL re-fetched live: the repository still pushed December 13, 2026 (MIT, not archived), v0.1.21 (November 6) still the newest release with the train paused fifty-three days, the README and site standing on the review-workbench pitch, and the Show HN thread still reading 7 points and no comments.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the install steps, the feature and harness-name enumerations, the command walkthroughs, and the docs commentary; the facts and the references that still ground claims are unchanged.

## See also

- [Whiteboard](../whiteboard/index.md) - the other review-first surface, a canvas where this is the codebase
- [VS Code + Copilot](../vscode-copilot/index.md) - the heavyweight default px0 benchmarks against
- [OpenChamber](../../agentic-development-environments/openchamber/index.md) - the session cockpit watching the runs px0 reviews
- [roborev](../../code-review/roborev/index.md) - the resident daemon automating the same commit-review loop
- [Surface Feature Matrix](../surface-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/px0-ai/px0 - repository, MIT, Go (pushed 2026-12-13, not archived)
- https://raw.githubusercontent.com/px0-ai/px0/HEAD/README.md - the feature set: PR review, harness handoff list, virtual rendering, remote mode, sandboxing, and the memory accounting; re-fetched 2026-11-15 with the review-workbench launchpad, unpushed-commit review, in-place quick edits, and Codeberg in the usage examples added, re-fetched again 2026-11-21 unchanged
- https://px0.ai/ - the product site: the performance claims, the four-harness headline, the review-workbench positioning, and the design-partner program grounding the Pricing note (re-fetched 2026-11-21)
- https://api.github.com/repos/px0-ai/px0/releases - the release list, v0.1.21 (2026-11-06, a compare link but no written changelog) the newest
- https://hn.algolia.com/api/v1/items/49683668 - the Show HN thread: 7 points, 0 comments, 2026-09-13, the thin-footprint record grounding the Cautions line
