---
title: px0
created: 2026-10-11
updated: 2026-12-29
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

A single Go binary with the web UI embedded (`go:embed`, no Electron, no Node, no CGO), installed by a curl script or built from source, that renders your working tree, any directory, or a pull request from GitHub, GitLab, Gitea or Forgejo, or Bitbucket Cloud in the browser.
Bare `px0` now opens a review workbench first: a launchpad across projects whose unsubmitted review drafts survive across sessions, with unpushed-commit review beside it, and in-place quick edits (Cmd/Ctrl+E, save with Cmd/Ctrl+S, unsaved-change protection when an agent prompt is overkill) are documented features rather than a workaround.
The review loop is the product: `px0 <pr-url>` opens scoped merge-base diffs in an ephemeral worktree, inline comments draft from the gutter, formal approvals submit to GitHub, and AI-generated commit messages and pushes go back to PR branches without a terminal.
Agent integration works through handoff rather than hosting: edits dispatch to Claude Code, Cursor Agent, Antigravity, OpenCode, Codex, Aider, or Goose per the README (the site headline counts four: Claude Code, Cursor Agent, Antigravity, and OpenCode), with multi-turn agent threads anchored to code ranges, live tool-step streams over SSE, and queued batch inline edits with overlap protection.
Navigation targets the reading case: fuzzy file and symbol search, workspace regex, about 280 languages tokenized through Chroma, virtual rows that open 400,000-line files, optional zero-config LSP, and a remote-first mode (`px0 -host 0.0.0.0`) that serves any VM, container, or CI runner with path-traversal and DNS-rebinding guards, refusing agent edits through public tunnel hostnames.

## Status

**Young, fast-moving, and thin on independent validation.**
1,869 stars, MIT, written in Go, created 2026-06-24, pushed 2026-10-08, as of 2026-10-16 (GitHub API).
The release train is active: v0.1.11 through v0.1.16 landed between 2026-09-28 and 2026-10-03, v0.1.17 (October 18) followed with a hardened LSP client lifecycle fixing deadlocks and races, a committed-changes diff view, and a status-bar flicker fix, v0.1.18 (October 19, intra-line diff character highlighting with insertion carets, merged from the project's first outside pull request), and v0.1.19 (October 20, the review bar relocated above the comments panel and a one-click Rebase with AI control that has the harness replay commits and resolve conflicts) and v0.1.20 (October 21, single-hunk staging, unstaging, and discarding from the visual diff viewer, hunk context-line expansion, and auto-staging of unstaged modifications on commit), then v0.1.21 (November 6) resumed the train above them after the pause, its release entry carrying a compare link but no written changelog.
The Show HN thread (2026-09-13, submitted by the author) drew 7 points and 0 comments, and no third-party coverage surfaced this run, so the footprint is GitHub-side; the site's "engineers at" logo wall (Google, Meta, Stripe, and a dozen more) is unverifiable social proof, and a design-partner program is recruiting teams of ten plus.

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
- [OpenChamber](../openchamber/index.md): the session cockpit for driving agents; OpenChamber supervises the runs, px0 supervises the code those runs produce.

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

## See also

- [Whiteboard](../whiteboard/index.md) - the other review-first surface, a canvas where this is the codebase
- [VS Code + Copilot](../vscode-copilot/index.md) - the heavyweight default px0 benchmarks against
- [OpenChamber](../openchamber/index.md) - the session cockpit watching the runs px0 reviews
- [roborev](../../code-review/roborev/index.md) - the resident daemon automating the same commit-review loop
- [Surface Feature Matrix](../surface-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/px0-ai/px0 - repository, MIT, Go, 1,869 stars, created 2026-06-24, pushed 2026-10-08 (GitHub API, as of 2026-10-16); re-fetched 2026-11-15 with the push date at November 6, 2026 and the repository not archived, re-fetched again 2026-11-21 (still pushed November 6, not archived), re-fetched 2026-12-12 (pushed December 9, 2026, not archived)
- https://raw.githubusercontent.com/px0-ai/px0/HEAD/README.md - the feature set: PR review, harness handoff list, virtual rendering, remote mode, sandboxing, and the memory accounting; re-fetched 2026-11-15 with the review-workbench launchpad, unpushed-commit review, in-place quick edits, and Codeberg in the usage examples added, re-fetched again 2026-11-21 unchanged
- https://px0.ai/ - the product site: the performance claims, the four-harness headline, the logo wall, and the design-partner program, re-fetched 2026-11-15 with the headline now reading review workbench and speed-first IDE and quick edits in the tagline, re-fetched again 2026-11-21 unchanged (a Slack community link and a docs, blog, and changelog set joining the footer)
- https://api.github.com/repos/px0-ai/px0/releases - the release train v0.1.11 through v0.1.16 (2026-09-28 to 2026-10-03), v0.1.17 (2026-10-18, LSP lifecycle hardening and the committed-changes diff view), v0.1.18 (2026-10-19, the intra-line diff highlighting pull request), v0.1.19 and v0.1.20 (2026-10-20 and 2026-10-21), and v0.1.21 (2026-11-06, a compare link but no written changelog) as the latest, re-fetched 2026-11-15 with v0.1.21 still latest, re-fetched again 2026-11-21 unchanged
- https://hn.algolia.com/api/v1/items/49683668 - the Show HN thread: 7 points, 0 comments, 2026-09-13, the thin-footprint record, re-fetched 2026-11-15 unchanged, re-fetched again 2026-11-21 unchanged
