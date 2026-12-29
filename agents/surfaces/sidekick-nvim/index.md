---
title: sidekick.nvim
created: 2026-12-05
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, surfaces, ai-editors, neovim, agent-hosts]
readability: 3
audience_notes: >
  Neovim users who want coding agent CLIs and Copilot's next-edit suggestions inside the editor.
  Assumes you know Neovim's LSP setup and already have a GitHub Copilot sign-in and at least one agent CLI.
---

sidekick.nvim is an Apache-2.0 Neovim plugin by the folke account that pairs Copilot LSP's next-edit suggestions with a built-in terminal for AI coding agent CLIs such as Claude, Gemini, Grok, Codex, and Copilot CLI.

## What it is

Next Edit Suggestions come from the official copilot-language-server: the plugin fetches suggestions when you pause typing or move the cursor, shows them as inline and block-level diffs with Treesitter highlighting, and lets you jump hunk by hunk before applying with `<Tab>`.
The integrated AI CLI terminal opens any coding agent CLI inside Neovim, pre-configured for Claude, Gemini, Grok, Codex, and Copilot CLI, with context-aware prompts that attach the file content, cursor position, and diagnostics.
A prompt library holds reusable prompts, sessions stay alive through tmux or zellij integration, and a file watcher reloads buffers the agents modify.
A statusline integration shows the Copilot LSP status, request progress, and preview text.
It requires Neovim 0.11.2 or newer and a working Copilot LSP configuration (sign in with `:LspCopilotSignIn`); the agent CLIs, tmux or zellij, and `lsof` and `ps` for session detection are optional.
A plugin API lets other plugins integrate with it and build custom workflows.

## Status

**Its footprint is thin for its size: 2,834 stars as of 2026-12-05 against two Hacker News stories of 9 and 2 points, and no release since March 2026.**
Maintained but intermittent: created 2025-09-26, the latest release v2.3.0 on March 20, 2026 (a `ctrl+x` blur change, a CLI range fix closing two issues, and a docs update), the last push on December 21, 2026 (a `--mode` to `--renderer` flag rename in the Zaly support work), following the December 8 Neovim URI API fix that ended a three-month quiet stretch, 182 forks, and 61 open issues and pull requests as of 2026-12-05.
The third-party Hacker News post of October 1, 2025 (item 45442168) drew 9 points and one comment, and the post of September 29, 2025 drew 2 points.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=folke/sidekick.nvim&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=folke/sidekick.nvim&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=folke/sidekick.nvim&type=date&legend=top-left" />
</picture>

## Strengths

- **One plugin covers the two ways agents touch Neovim: inline edit suggestions from Copilot LSP and a terminal for the agent CLIs you already subscribe to.**
- Session persistence through tmux or zellij keeps agent sessions alive across editor restarts.
- Apache-2.0, no paid tier, and any installed CLI works, with five pre-configured.
- The README ships a copy-paste `lazy.nvim` config, and `:checkhealth sidekick` diagnoses a broken setup.

## Cautions

- **The edit suggestions depend on GitHub's Copilot LSP server and a Copilot sign-in, so the inline half of the plugin is tied to one vendor.**
- The agents run in a built-in terminal with the CLI's own interface; the plugin's part is the prompt context it attaches and the file reloads it performs.
- The release train is slow: v2.3.0 of March 20, 2026 is the latest release and pushes are sparse (September 8, then December 8, 2026), so fixes can sit for months.
- Coverage is two small threads (9 and 2 points), with no independent review found this run.
- Session detection relies on `lsof` and `ps` on Unix-like systems and is marked optional.

## Pricing

Free and Apache-2.0, with no paid tier.
The next-edit suggestions need a GitHub Copilot subscription, and the agent CLIs run on their own subscriptions or keys.

## Compared to

- [Avante.nvim](../../harnesses/avante-nvim/index.md) - the Neovim agent harness with its own model calls and a 300-point launch thread; choose it for a Cursor-like agent inside the editor, and sidekick.nvim to run the CLIs you already use beside Copilot's suggestions.
- [Claudian](../claudian/index.md) - an Obsidian plugin hosting seven agent CLIs with a shared project memory; choose it when the working material is a note vault.
- [VS Code + Copilot](../vscode-copilot/index.md) - the editor where Copilot's suggestions and agent mode are first-party; choose it when you want the vendor's whole surface rather than Copilot LSP wired into Neovim by hand.

## Bottom line

Recommended for Neovim users with a Copilot subscription who want their agent CLIs one keybinding away.
Not for anyone who wants structured agent output in the editor or a plugin on a weekly release train.

## Changes

- 2026-12-05 - Created.
- 2026-12-09 - Volatile re-verification on the pushed signal: the repository pushed December 8, 2026 (a Neovim URI API fix, its first commit since September 8), ending the three-month quiet stretch, with the release train unchanged at v2.3.0 (March 20).
- 2026-12-14 - Rotation re-verification on the pushed signal, every cited URL re-fetched live: the repository pushed December 13, 2026 (a Zaly support feature), one day after the December 8 commit that ended the three-month quiet stretch, with the release train unchanged at v2.3.0 (March 20) and the open-issue count unchanged at 61.
- 2026-12-17 - Rotation re-verification with every cited URL re-fetched live (5 answering 200, the api.github.com URL answering 403 to the batched fetch while the authenticated gh api reads it, so no dead source): the README re-read with the NES and terminal feature set standing, the release list still headed by v2.3.0 (March 20, 2026) above v2.2.0 and v2.1.0, open issues re-read at 60, the HN footprint re-read at 9 points and 1 comment, and the repository pushed December 13, 2026 (Apache-2.0, not archived).

- 2026-12-22 - Volatile re-verification on the pushed signal: the repository pushed December 21, 2026 (a `--mode` to `--renderer` flag rename in the Zaly support work, Apache-2.0, not archived), the release train unchanged at v2.3.0 (March 20).

- 2026-12-29 - Rotation re-verification, every cited URL re-fetched live: the repository unchanged since the December 21 push (Apache-2.0, not archived), the release train still headed by v2.3.0 (March 20, 2026), the README and release pages standing on the recorded feature set, and the two-thread HN footprint standing.

## See also

- [Avante.nvim](../../harnesses/avante-nvim/index.md) - the other Neovim member, filed in harnesses as an agent of its own.
- [Claudian](../claudian/index.md) - the Obsidian host of seven agent CLIs, admitted the same day from the same list.
- [VS Code + Copilot](../vscode-copilot/index.md) - the home editor of the Copilot LSP server that sidekick.nvim reuses.
- [Codex](../../harnesses/codex/index.md) - one of the pre-configured CLIs.
- [Claude Code](../../harnesses/claude-code/index.md) - the CLI the README's own keybinding example opens.

## References

- https://github.com/folke/sidekick.nvim - the README: features, requirements, keybindings, and the lazy.nvim setup, fetched 2026-12-05
- https://github.com/folke/sidekick.nvim/blob/main/LICENSE - the Apache License 2.0 text
- https://github.com/folke/sidekick.nvim/releases/tag/v2.3.0 - the March 20, 2026 release notes
- https://github.com/folke/sidekick.nvim/releases - the release list (v2.2.0 of March 20 and v2.1.0 of October 23, 2025 below it)
- https://api.github.com/repos/folke/sidekick.nvim - stars, forks, creation date, license, and the last push, read 2026-12-05
- https://hn.algolia.com/api/v1/search?query=sidekick.nvim&tags=story - the two stories found (9 points with one comment, and 2 points), fetched 2026-12-05
- https://hn.algolia.com/api/v1/items/45442168 - the third-party post and its single comment, fetched 2026-12-05
