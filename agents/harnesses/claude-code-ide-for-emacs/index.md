---
title: Claude Code IDE for Emacs
created: 2026-12-05
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, harness, emacs, editor-agent, claude-code, llm=glm-5.3-flash]
readability: 3
audience_notes: >
  Emacs users who already run the Claude Code CLI in a shell and want the agent to see their buffers.
  Assumes you know Claude Code's terminal interface and what an MCP server is.
---

Claude Code IDE for Emacs ([manzaltu/claude-code-ide.el](https://github.com/manzaltu/claude-code-ide.el)) is a GPL-3.0 Emacs Lisp package that embeds the Claude Code CLI in an editor side-window and bridges the editor to it over the Model Context Protocol, so the agent reads the active file, the selection, and buffer diagnostics and offers its edits through ediff.
**Its claim to the harnesses category is the same as Avante.nvim's, the editor integration for one harness, with one difference: it runs no agent loop of its own, so everything it adds is editor state.**
## What it is

Claude Code IDE for Emacs is a GPL-3.0 Emacs Lisp package maintained in Yoav Orot's personal repository that pairs the Claude Code CLI with your Emacs buffers over MCP.
The agent reads the active file, the selection, and diagnostics, and proposes its edits through ediff before anything lands, with several instances per project each carrying the editor's context.
Free and open source, installed from git, with no tagged releases.
## Status

**Active.**
Default branch last committed 2026-11-20, unchanged as of 2026-12-30 (GitHub API).
97 open issues as of 2026-12-05.
No releases.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=manzaltu/claude-code-ide.el&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=manzaltu/claude-code-ide.el&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=manzaltu/claude-code-ide.el&type=date&legend=top-left" />
</picture>

## Strengths
- The agent works from what you are looking at: active file, selection, and diagnostics reach the CLI without pasting.
- Edits arrive as ediff sessions, so review happens before a change lands in the buffer.
- Emacs becomes a tool surface: xref, tree-sitter, imenu, and project.el tools are built in, and any Emacs function can be registered as an MCP tool.
- Several instances per project, each with its own MCP server, share the editor context.
- A 782-point thread from a third party, seventeen months of history from June 2025 to November 2026, and a GPLv3 source tree anyone can fork.
## Cautions
- The README calls it early development, there is no tagged release, and installation is from git, so every update is an unpinned commit.
- `claude-code-ide-enable-execute-code` defaults to t, so the model can evaluate Elisp in your editor through the executeCode MCP tool until you set it to nil.
- One vendor only: the package drives the Claude Code CLI and documents no provider configuration, so your model choice is the CLI's.
- It adds no harness capability: subagents, hooks, skills, memory files, cloud sessions, and schedules stay whatever the CLI provides, and the README documents none of them.
- Ninety-seven open issues against 12 contributors is a thin maintenance ratio for an editor dependency.
- The bridge is an MCP server the package runs inside Emacs over HTTP and WebSocket (the `websocket` and `web-server` dependencies), so the editor process itself serves the agent.
## Pricing
Free and open source under GPL-3.0.
Model cost is whatever the Claude Code CLI charges, a subscription or API usage tracked in the [Claude Code](../claude-code/index.md) note.
## Compared to
- [Claude Code](../claude-code/index.md): the harness itself; the package gives its CLI the editor's context but changes nothing about how the agent runs.
- [Avante.nvim](../avante-nvim/index.md): the Neovim counterpart that runs its own agent loop against providers you configure; Avante.nvim for provider choice, this package for staying inside the vendor's harness.
- [agent-shell](../../surfaces/agent-shell/index.md): the Emacs package that runs 25 agent CLIs in native buffers over the Agent Client Protocol with no terminal emulation; agent-shell for several agents, this package for Claude Code's own interface.
## Bottom line
**Recommended for Emacs users who already live in the Claude Code CLI and want it to read their buffers and propose edits through ediff.**
Not for anyone who wants a released package, a second provider, or a multi-agent editor client.
## Changes

- 2026-12-05 - Created.
- 2026-12-10 - Rotation re-verification, re-fetching every cited reference (all live): the repository unchanged (pushed 2026-11-20, no releases on the feed), against the GitHub API.
- 2026-12-16 - Rotation re-verification, re-fetching every cited reference (all live): the README still carrying its early-development notice with no tagged release, the GPL-3.0 LICENSE file live, against the repository.
- 2026-12-20 - Rotation re-verification, re-fetching every cited reference (all live; the LICENSE blob answered 429 in the batch and 200 on retry): the repository unchanged (pushed 2026-11-20, no releases on the feed), against the GitHub API.
- 2026-12-27 - Rotation re-verification, re-fetching every cited reference (all live): the repository unchanged (pushed 2026-11-20, no releases on the feed), against the GitHub API.
- 2026-12-30 - Rotation re-verification, re-fetching every cited reference (all live): the repository unchanged (pushed 2026-11-20, no releases on the feed), against the GitHub API.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue evidence, and the no-releases fact per the owner's Status ruling, removing the star, fork, contributor, and thread-adoption prose, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the command, package, and install-method enumerations; the facts and the references that still ground claims are unchanged.

## See also

- [Harness Feature Matrix](../harness-feature-matrix/index.md) - the category comparison this note joins
- [Claude Code](../claude-code/index.md) - the harness this package embeds
- [Avante.nvim](../avante-nvim/index.md) - the Neovim counterpart with its own agent loop
- [agent-shell](../../surfaces/agent-shell/index.md) - the multi-agent Emacs client over ACP
- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the tracker this section extends

## References

- https://github.com/manzaltu/claude-code-ide.el - repository: GPL-3.0 license, open issues, pushed date, and the empty releases feed, read through the GitHub API 2026-12-05
- https://github.com/manzaltu/claude-code-ide.el/blob/main/README.org - the features, prerequisites, install methods, command table, and the early-development statement, fetched 2026-12-05
- https://github.com/manzaltu/claude-code-ide.el/blob/main/claude-code-ide.el - the package header (version, dependencies, license grant) and the execute-code default, read 2026-12-05
- https://github.com/manzaltu/claude-code-ide.el/blob/main/claude-code-ide-emacs-tools.el - the built-in Emacs MCP tools, read 2026-12-05
- https://github.com/manzaltu/claude-code-ide.el/blob/main/LICENSE - the GNU GPL version 3 text, read 2026-12-05
- https://news.ycombinator.com/item?id=44811567 - the 782-point third-party thread of 2025-08-06 and its reservations, read through the Algolia API 2026-12-05
