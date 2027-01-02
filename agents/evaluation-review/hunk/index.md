---
title: Hunk
created: 2026-10-06
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, llm=deepseek-v4.1-flash, evaluation, code-review, terminal, diff, human-in-the-loop]
readability: 3
audience_notes: >
  Engineers reviewing agent-authored diffs in a terminal who want the whole changeset as one readable stream with the agent's reasoning inline.
  Assumes you know what a unified diff is.
---

Hunk is a free, MIT-licensed, review-first terminal diff viewer from Modem, built to review agent-authored changesets as one multi-file stream with the agent's annotations rendered beside the code they explain.

**Hunk judges nothing itself: its whole product is making the human's read of the changeset faster, which makes it the terminal counterpart to a browser review surface like Plannotator.**

## What it is

A TUI built on OpenTUI and Pierre diffs that reviews working trees, commits, GitHub PRs, patches piped from stdin, and raw file comparisons in one scrollable stream with a sidebar.
Agents annotate inline: a session comment API (hunk session comment add and apply) drops summary, rationale, and author above the hunk it explains, and a pointer skill (installed with `npx skills add modem-dev/hunk -g --skill hunk-review`) that runs `hunk skill show`, falling back to `hunk skill path`, teaches any agent to drive a live review session from another terminal, so the instructions always match the Hunk version on your PATH.
Git, Jujutsu, and Sapling are first-class (native revsets per VCS), watch mode reloads as the tree changes, and Hunk doubles as a pager and git difftool.
Install paths are a standalone binary (a checksum-verified install script), npm hunkdiff, Homebrew, mise, and Nix, on macOS, Linux, and Windows; extensions are plain TypeScript; it also ships as a default tool in Omarchy.
The maker is Modem (modem.dev), the company credited in hunk.dev's footer.

## Status

**Active.**
Created 2026-03-17, pushed 2026-12-31, with PRs still landing, the latest #1576.
Latest release v0.27.0, published 2026-12-29.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=modem-dev/hunk&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=modem-dev/hunk&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=modem-dev/hunk&type=date&legend=top-left" />
</picture>

## Strengths

- One surface for the whole changeset, instead of per-file paging through a plain diff.
- Agent reasoning in context, above the hunk it explains, labeled separately from human notes.
- Live-session control: the agent steers the running review rather than dumping a diff.
- First-class Jujutsu and Sapling support, which the terminal diff incumbents lack.

## Cautions

- It renders and annotates but decides nothing: no metrics, no CI gate, no machine verdict, so pair it with a judging column from this category.
- Pre-1.0 with fast churn: 0.21 through 0.23 all landed within September 2026.
- The curl-pipe install script is the default path (checksum-verified with a GitHub fallback), worth weighing for supply-chain-sensitive teams.
- Thin independent discussion: almost nobody has publicly argued with it yet, so the endorsements are the main third-party evidence.

## Pricing

Free and open source under MIT.
No paid tier is recorded for Hunk or its maker (as of 2026-10-06).

## Compared to

- [Plannotator](../plannotator/index.md): the browser sibling, with plan review and hooks in ten harnesses; Hunk is terminal-native and PR-aware through hunk gh, but its annotations do not feed back into a live harness session the way Plannotator's do.
- delta and difftastic: the terminal diff incumbents render prettier diffs but offer no review UI, no multi-file stream, and no annotation surface, per Hunk's own comparison table.
- lumen: the closest clone by that same table, matching the review-first stream without the inline agent annotations.

## Bottom line

**Recommended for engineers whose agent loop ends in a terminal and who want one fast, annotated read of everything the agent touched.**
Not for CI gating and not for anyone expecting a machine verdict; Hunk deliberately judges nothing.

## Changes

- 2026-10-06 - Created.
- 2026-10-07 - Added the modem-dev/hunk star history chart to the Status section.
- 2026-10-13 - Recorded the v0.24.0-beta.0 prerelease (2026-10-13) opening the 0.24 line, stable unchanged at v0.23.0, and refreshed repository counts.
- 2026-10-16 - Recorded the v0.24.0-beta.1 prerelease (2026-10-15), stable unchanged at v0.23.0, and the npm weekly count (about 5.4k).
- 2026-10-21 - Recorded the v0.24.0 stable release (2026-10-19), which ends the v0.23.x stable line.
- 2026-10-25 - Recorded the v0.24.1 stable release (2026-10-25) and refreshed the activity line.
- 2026-11-05 - Refreshed the activity line: the default branch moved 2026-11-04 with dependency security upgrades (shell-quote and zod past their advisories, PR 1256), v0.24.1 still the newest release.
- 2026-11-08 - Refreshed the activity line: the default branch moved 2026-11-07 with a keypad-navigation fix and three extension-marketplace additions, v0.24.1 still the newest release.
- 2026-11-11 - Refreshed the activity line: the default branch moved 2026-11-10 with a v0.25.0 release preparation (plus agent-skill version guidance and a GitHub Actions group bump), v0.24.1 still the newest published release.
- 2026-11-14 - Recorded the v0.25.0 stable release (2026-11-11), which ends the 0.24 line and removes the deprecated `--fast` flag while publishing the generated 0.25 release pages and listing hunk-workspace in the extension directory, and refreshed the activity line (the default branch moved 2026-11-13 with the hunk-goodies extension-directory listing, PR 1273).
- 2026-11-22 - Refreshed the activity line: pushed date moved to 2026-11-21 with the hunk.review.copySelectedHunk copy command, unchanged-lines row rendering in the web diff, a pager fix letting short plain text exit the fallback less pager, and four extension-directory listings (hunk-review-comments-extension, hunk-review-sidebar, hunk-stage, hunk-markdown-preview); v0.25.0 still the newest release.
- 2026-11-24 - Rotation re-verification: every cited URL re-fetched and live, the activity line refreshed to the 2026-11-22 push (the web review UI's navigation-key, first-note, mirroring, load-order, and oversized-review fixes, headless-review shutdown signals, and symlink reading), v0.25.0 still the newest release, the npm week added (4,367 installs, 2026-11-16 to 2026-11-22), and the skill sentence sharpened to the pointer-skill mechanism (`hunk skill show`, with `hunk skill path` as the fallback); the Plannotator comparison's harness count corrected to ten.
- 2026-11-27 - Refreshed the activity line: the default branch moved 2026-11-24 and 11-25 (GitHub reviews served in the browser through `--web`, a bidi and invisible character spoofing fix, a filter-matches-nothing message, and a unified-diff chunk fix); v0.25.0 still the newest release.
- 2026-12-01 - Refreshed the activity line: pushed moved to 2026-11-30 on a side-branch push with the default branch unchanged since 2026-11-25; v0.25.0 still the newest release.
- 2026-12-07 - Rotation re-verification: every cited URL re-fetched and live, the activity line refreshed to the 2026-12-06 push (the HUNK_RUNTIME_DIR override, PR 1192, pager OSC 1717 diff line metadata for LazyGit staging, PR 1341, and CI runner-mirror fixes), v0.25.0 still the newest release, and the npm week added (8,756 installs, 2026-11-30 to 2026-12-06).
- 2026-12-09 - Recorded the v0.26.0-beta.0 prerelease (2026-12-07, the generated 0.25 release pages published) opening the 0.26 line and refreshed the activity line: pushed moved to 2026-12-09 with the sandbox-limit fix in Hunk reviews (PR 1388) and terminal syntax preserved in standalone Hunk (PR 1387).
- 2026-12-12 - Refreshed the activity line: pushed moved to 2026-12-10 with the production-React build fix stopping memory growth on reloads (PR 1395); v0.26.0-beta.0 still the newest prerelease and v0.25.0 the newest stable release.
- 2026-12-14 - Recorded the v0.26.0-beta.1 prerelease (2026-12-14) and refreshed the activity line: pushed moved to 2026-12-14 with the beta.1 preparation (PRs 1389 and 1400) and the 12-12 session restore after a terminal restart through OSC 7577 (PR 1394); v0.25.0 still the newest stable release.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and live (the GitHub API URLs answer the shared unauthenticated limit in the batch and were read through the authenticated API), recorded the v0.26.0 stable release (2026-12-14), which ends the 0.25 stable line and packages the beta-line changes the note already lists; pushed stays 2026-12-14.
- 2026-12-19 - Corrected the push reading: the repository-level 2026-12-19 move is a side-branch push with the default branch still at 2026-12-14; v0.26.0 still the newest release.
- 2026-12-23 - Refreshed the activity line: pushed moved to 2026-12-23 with the default branch's 12-22 and 12-23 batch (the complete-file browser open behind `hunk open --web`, PR 1422, then fixes and one perf commit across the diff, web, CLI, and security surfaces, PRs 1423 through 1436, among them the dedicated PR security-review workflow pinning hunk-reviewed, PR 1431); v0.26.0 still the newest release.
- 2026-12-25 - Refreshed the activity line: the default branch moved 2026-12-25 with the UI draw-performance batch (once-per-keypress drawing, visible-rows-first painting, and the wrapped-review resize fix); v0.26.0 still the newest stable release.
- 2026-12-28 - Refreshed the activity line: pushed moved to 2026-12-27 with the default branch's 12-27 batch (keyboard replies kept targeted after a note is edited, PR 1553, patched WebSocket and workspace-tooling advisories, PR 1552, and the pty session-daemon test work, PR 1554), and recorded the v0.27.0-beta.0 prerelease (2026-12-23, complete files in the browser behind `hunk open --web` and embeddable review pages), opt-in against 0.26.0; v0.26.0 still the newest stable release.
- 2026-12-29 - Recorded the v0.27.0 stable release (2026-12-29, the changelog publication, PR 1565, and the publish, PR 1566) after the v0.27.0-beta.1 prerelease (2026-12-28, the startup isolation work, PR 1564, and the Bun startup-files-in-cwd fix, PR 1562), and refreshed the activity line: pushed moved to 2026-12-29 with the Modem credit moved to modem.ai (PR 1468); the update channels now serve 0.27.0.
- 2027-01-01 - Refreshed the activity line: the default branch moved 2026-12-31 with the inline note-card theme backgrounds fix (PR 1540), the session-list daemon-reachability field (PR 1535), and the character-anchored highlights fix (PR 1576); v0.27.0 still the newest stable release.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Plannotator](../plannotator/index.md) - the browser-based sibling review surface
- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins
- [OpenCodeReview](../../code-review/open-code-review/index.md) - the machine-reviewed counterpart for the same diffs

## References

- https://github.com/modem-dev/hunk - repository and topics
- https://api.github.com/repos/modem-dev/hunk/readme - features, install paths, the agent workflow, and the comparison table
- https://api.github.com/repos/modem-dev/hunk/releases - the v0.23.0 line and cadence
- https://hunk.dev - the product pitch, endorsement quotes, and the Modem attribution
- https://hunk.dev/docs/agents/comments-and-annotations/ - the session comment API behind the inline annotations
- https://hunk.dev/docs/agents/review-with-an-agent/ - the skill-file and session-command agent workflow
- https://hn.algolia.com/api/v1/items/48043804 - the largest HN story, 4 points and zero comments, cited as the thin-footprint signal
