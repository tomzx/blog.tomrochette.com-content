---
title: PeerSpec
created: 2026-12-29
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, spec-driven-development, spec-review, desktop-app, collaboration]
readability: 3
audience_notes: >
  Engineers who review specifications with teammates and coding agents before handing a plan to a coding harness.
  Assumes you keep specs in a git repository and have driven an agent CLI.
---

PeerSpec is a free open-source desktop app for collaborative spec-driven development: teammates review Markdown specifications and HTML designs together in a Rust and Tauri reader where discussions stay pinned to the passages they are about, and each person drives their own Codex CLI, Claude Code, or OpenCode setup against the same files.

## What it is

A cross-platform desktop reader and review surface, built in Rust with Tauri under a React and TypeScript interface, with an Android companion that pairs to a PC over local Wi-Fi.
It opens `.specs/`, `specs/`, and OpenSpec's `openspec/changes/` and `openspec/specs/` folders by default, and it keeps discussions, drafts, and history in local storage rather than in your repository.
In a trusted project, agents can edit spec files directly and proposals land as in-place edits with undo; an untrusted project allows reading and comments with agents disabled.
It is built by a solo developer (the stefan-foo GitHub account) and dogfooded: the app's own specifications live in the repository's `.specs/` folder.

## Status

Active and brand new: repository created 2026-12-19, 2 stars as of 2026-12-29, pushed 2026-12-29, with desktop releases at 0.0.2 (Windows x64, unsigned installer) and 0.0.1 (macOS 14+ on Apple silicon), the Android companion at 0.1.1, and Linux served by build-from-source instructions rather than an installer (as of 2026-12-29).
The docs carry eleven feature guides with per-area validation commands, and the download page labels the desktop build a prerelease with published SHA-256 checksums.
The independent footprint is empty: a title-exact Hacker News search returns no stories at all as of 2026-12-29, so there is no community signal to weigh yet.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=stefan-foo/peer-spec&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=stefan-foo/peer-spec&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=stefan-foo/peer-spec&type=date&legend=top-left" />
</picture>

## Strengths

- The review surface is the half most SDD tooling leaves out: discussions pinned to the exact passage they concern survive revision, which issue threads and chat logs do not.
- It is agent-agnostic in the same way the category's CLIs are: you bring your own Codex CLI, Claude Code, or OpenCode, and your own skills surface in discussions through a `$` picker.
- The specs never leave your repository, and the OpenSpec folder support makes it a ready-made front end for an existing delta-proposal ledger.
- A plugin SDK allows custom viewers (a decision table beside requirements) and checks (a proposal validated against team rules) without a platform account.

## Cautions

- Two stars and ten days of history: no track record, no community, one steward.
- The Windows installer is unsigned, so every install starts with an OS warning.
- The Commons Clause condition on the Apache-2.0 grant forbids selling the software or services whose value derives from it, which rules out commercial redistribution.
- Once agents are enabled, cloud providers may receive prompts and project content, and the app does not restrict agent file permissions.

## Pricing

Free and open source; no paid tier or hosted service exists (as of 2026-12-29).
The first-party material is licensed under Apache-2.0 subject to the Commons Clause License Condition v1.0: the grant excludes the right to sell the software or a product or service whose value derives, entirely or substantially, from it.

## Compared to

OpenSpec: the CLI produces and archives the delta proposals; PeerSpec reads the same folders and adds the human review and discussion layer, so they compose rather than compete.
GitHub Spec Kit: the methodology CLI whose constitution, spec, and plan files are exactly what PeerSpec reviews; use Spec Kit to run the workflow and PeerSpec to argue about its output with a team.
Spec Kitty: a repo-native mission pipeline that executes work packages behind governance gates; PeerSpec executes nothing and is only the pre-plan review room.

## Bottom line

Recommended for teams that already keep specifications in git and want a shared, passage-pinned review room with their existing agents attached.
Not for solo work inside one editor, for anyone who needs a signed installer, or for commercial redistribution under the Commons Clause.

## Changes

- 2026-12-29 - Created.

- 2027-01-01 - Rotation re-verification of every cited source (all alive: the repository, the LICENSE's Commons Clause terms unchanged, the README's project-access defaults and untrusted-project rule, the feature guides' index, the v0.0.2 release atom, the product and download pages still listing desktop 0.0.2, macOS 0.0.1, and Android 0.1.1, and the light-theme chart URL live on solo retry after the batched check's 403); the repository stays at its 2026-12-29 push with no new release, and still no Hacker News story.

## See also

- [OpenSpec](../openspec/index.md) - the delta-ledger toolkit whose `openspec/` folders PeerSpec reads natively.
- [GitHub Spec Kit](../spec-kit/index.md) - the methodology CLI whose spec and plan files are the kind PeerSpec reviews.
- [Spec Kitty](../spec-kitty/index.md) - the repo-native execution pipeline on the other side of the plan handoff.
- [PDD Kit](../pdd-kit/index.md) - the product-model answer to the same pre-build question, from a solo steward of the same size.

## References

- https://github.com/stefan-foo/peer-spec - the repository: description, tree (crates, desktop, android, sdk, docs), license assertion, and activity dates (as of 2026-12-29) <!-- preflight-license: unknown -->
- https://raw.githubusercontent.com/stefan-foo/peer-spec/main/LICENSE - the license read in full: Apache-2.0 subject to the Commons Clause License Condition v1.0 sale restriction
- https://raw.githubusercontent.com/stefan-foo/peer-spec/main/README.md - the install matrix, project access defaults (.specs/, specs/, openspec/), and untrusted-project rules
- https://api.github.com/repos/stefan-foo/peer-spec/releases/tags/v0.0.2 - the Windows 0.0.2 and Android 0.1.1 release notes, unsigned-installer warning and checksums
- https://raw.githubusercontent.com/stefan-foo/peer-spec/main/docs/features/README.md - the eleven feature guides and their validation commands
- https://peerspec.byintent.dev/ - the product page: passage-pinned discussions, HTML design refinement, agent and skill integration
- https://peerspec.byintent.dev/download - the download page: desktop 0.0.2 prerelease, macOS 0.0.1, Android 0.1.1, Linux via source
- https://hn.algolia.com/api/v1/search?query=%22PeerSpec%22&restrictSearchableAttributes=title&tags=story - zero story hits on 2026-12-29, the absence-of-coverage check
- https://raw.githubusercontent.com/Engineering4AI/awesome-spec-driven-development/main/README.md - the entrant source listing PeerSpec under Specification Tools (2026-12-28)
