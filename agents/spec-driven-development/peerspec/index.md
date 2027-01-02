---
title: PeerSpec
created: 2026-12-29
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, spec-driven-development, spec-review, desktop-app, collaboration, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who review specifications with teammates and coding agents before handing a plan to a coding harness.
  Assumes you keep specs in a git repository and have driven an agent CLI.
---

PeerSpec is a free open-source desktop app for collaborative spec-driven development: teammates review Markdown specifications and HTML designs together in a Rust and Tauri reader where discussions stay pinned to the passages they are about, and each person drives their own Codex CLI, Claude Code, or OpenCode setup against the same files.

## What it is

A cross-platform desktop reader and review surface built in Rust with Tauri, with an Android companion that pairs to a PC over local Wi-Fi and a plugin SDK for custom viewers and checks.
It reads the spec folders your project already keeps, keeps discussions, drafts, and history in local storage rather than in your repository, and lets each person drive their own coding agent against the same files.
Licensed under Apache-2.0 with the Commons Clause no-sale condition, built and dogfooded by a solo developer (the stefan-foo GitHub account).

## Status

**Active.**
Pushed 2026-12-29.
Latest desktop release 0.0.2, with the Android companion at 0.1.1 (as of 2026-12-29).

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
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the folder-name enumeration and the trusted-project behavior detail, and added the license; the facts and the references that still ground claims are unchanged.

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
