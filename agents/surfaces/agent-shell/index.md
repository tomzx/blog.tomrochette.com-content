---
title: agent-shell
created: 2026-12-05
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, surfaces, ai-editors, emacs, agent-hosts, acp, llm=glm-5.3-flash]
readability: 3
audience_notes: >
  Emacs users who already run coding-agent CLIs such as Claude Code or Gemini CLI and want them inside their editor.
  Assumes you know what an agent CLI is and have a subscription or API key for one; the Agent Client Protocol is explained where it matters.
---

agent-shell is Álvaro Ramírez's GPL-3.0 Emacs package that runs Claude Code, Gemini CLI, Codex, and 23 other agent CLIs in native Emacs buffers over the Agent Client Protocol (ACP).

## What it is

agent-shell brings the agents to Emacs with its buffers and bindings and no terminal emulation, and talks to each one over ACP through the author's acp.el package, on top of shell-maker and comint.
It works with 30 agents as of 2027-01-01, among them Claude Code, Codex, Gemini CLI, GitHub Copilot, Grok Build, OpenCode, Cursor, Cline, DeepSeek Harness, Kimi Code CLI, Qwen Code, Qoder CLI, Codebuddy, and Command Code, plus any other agent that speaks ACP.
Some agents carry ACP built in (Gemini CLI) and others need an adapter package (claude-code-acp for Claude Code, codex-acp for Codex), and the README's FAQ states that agents without ACP are out of scope.
Sessions live in a comint shell or in a viewport for paging through earlier interactions, with thought, tool call, and activity sections that fold, a prompt history, and a traffic viewer for the ACP exchange.
MCP servers can be declared once in `agent-shell-mcp-servers` so the configuration is not repeated for every agent.
An experimental mode runs agents in devcontainers or Docker containers.
It installs from MELPA with acp.el and shell-maker as dependencies, and the package header reads version 1.1.21 with Emacs 29.1 as the minimum.

## Status

**Active.**
Pushed December 31, 2026 (GitHub API, as of 2027-01-01), with 13 open issues and pull requests.
No releases; the version lives in the package header, and MELPA is the versioned channel.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=xenodium/agent-shell&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=xenodium/agent-shell&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=xenodium/agent-shell&type=date&legend=top-left" />
</picture>

## Strengths

- **Twenty-five agent CLIs sit behind one protocol, with a stated rule for growth: an agent that speaks ACP can join, and one that does not is out of scope rather than shimmed.**
- Native buffers instead of a terminal emulator, so responses are ordinary text that Emacs commands can search, copy, and fold.
- The ACP traffic viewer settles whether the agent or agent-shell is at fault, which the README calls the most useful piece of information for diagnosing issues.
- MCP servers are configured once for every agent.

## Cautions

- **The host can offer only the slash commands and skills an agent advertises over ACP, so a CLI's native features can be missing in the buffer, and the README says so in its FAQ.**
- The README names no instruction file of its own (no AGENTS.md mention), so project instructions are each agent's business.
- No tagged GitHub release: the version is a package header and MELPA is the channel, so a reproducible pin needs the package archive rather than a tag.
- The README opens with a funding appeal and names one author, so maintenance rests on one sponsor-funded maintainer and the contributors around them.
- Remote hosts over TRAMP hung at loading until a direct asynchronous process workaround (#872), which the FAQ documents.
- GPL-3.0, a license the README never states; the LICENSE file and the repository's license field carry it.
- A long tail of related packages (dashboards, sidebars, notifications, transcripts) extends it, none of which this note verifies.

## Pricing

Free and GPL-3.0, with no paid tier and a GitHub Sponsors appeal at the top of the README.
You pay each agent's provider through that agent's own subscription or API key.

## Compared to

- [sidekick.nvim](../sidekick-nvim/index.md) - the Neovim member pairing Copilot next-edit suggestions with a terminal for AI CLIs; choose it in Neovim, and agent-shell in Emacs when you want buffers instead of a terminal emulator.
- [Waku](../waku/index.md) - the desktop member driving nine agent CLIs from one timeline; choose it for a GUI, and agent-shell to stay inside Emacs.
- [Zed](../zed/index.md) - the editor whose team developed ACP with Google's, per the launch post; choose it for a full editor built around the protocol, and agent-shell to keep your own configuration.
- [Avante.nvim](../../harnesses/avante-nvim/index.md) - the harnesses member running its own agentic loop in Neovim on your providers; it is an agent, where agent-shell is a host for agents with their own CLIs.

## Bottom line

Recommended for Emacs users who already run coding-agent CLIs and want them in buffers under their own keys.
Not for anyone who wants a GUI, a mobile or cloud surface of its own, or a tagged release to pin.

## Changes

- 2026-12-05 - Created.
- 2026-12-09 - Volatile re-verification on the pushed signal: the repository pushed December 9, 2026 (GPL-3.0, not archived), still no tagged release.
- 2026-12-10 - Volatile re-verification on the pushed signal: the repository pushed December 10, 2026 (GPL-3.0, not archived), still no tagged release.
- 2026-12-11 - Volatile re-verification on the pushed signal: the repository pushed December 11, 2026 (GPL-3.0, not archived), still no tagged release.
- 2026-12-13 - Volatile re-verification on the pushed signal: the repository pushed December 13, 2026 (GPL-3.0, not archived), still no tagged release.
- 2026-12-15 - Rotation re-verification with every cited URL re-fetched live (11 answering 200, the two api.github.com URLs answering 403 to the batched fetch while the authenticated gh api reads them, so no dead source): the package header re-read at version 1.0.5 above the recorded 0.99.7, the README roster re-read at 26 supported agents above the recorded 25, still no tagged release with MELPA still the versioned channel, and open issues re-read at 15; the repository pushed December 14, 2026 (GPL-3.0, not archived).
- 2026-12-17 - Volatile re-verification on the pushed signal: the repository pushed December 17, 2026 (GPL-3.0, not archived), still no tagged release.
- 2026-12-19 - Volatile re-verification on the pushed signal: the package header re-read at version 1.0.9 above the recorded 1.0.5, the README roster re-read at the same 26 supported agents, still no tagged release with MELPA the versioned channel; the repository pushed December 18, 2026 (GPL-3.0, not archived).
- 2026-12-22 - Volatile re-verification on the pushed signal: the package header re-read at version 1.1.2 above the recorded 1.0.9, the README roster unchanged at 26 supported agents, the repository pushed December 21, 2026 (GPL-3.0, not archived).
- 2026-12-23 - Volatile re-verification on the pushed signal: the package header re-read at version 1.1.5 above the recorded 1.1.2, the repository pushed December 23, 2026 (GPL-3.0, not archived), still no tagged release.
- 2026-12-28 - Volatile re-verification on the pushed signal: the package header re-read at version 1.1.8 above the recorded 1.1.5, the README roster re-read at 27 supported agents above the recorded 26, the repository pushed December 27, 2026 (GPL-3.0, not archived), still no tagged release.
- 2026-12-30 - Volatile re-verification on the pushed signal: the package header re-read at version 1.1.12 above the recorded 1.1.8, the README roster re-enumerated at the same 27 start commands, the repository pushed December 29, 2026 (GPL-3.0, not archived), still no tagged release. The December 17 and December 19 bullets returned to date order.
- 2027-01-01 - Volatile re-verification on the pushed signal: the package header re-read at version 1.1.21 above the recorded 1.1.12, the README roster re-enumerated at 30 start commands (three above the recorded 27, Qoder CLI, Codebuddy, and Command Code the new starts), the repository pushed December 31, 2026 (GPL-3.0, not archived), still no tagged release.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [sidekick.nvim](../sidekick-nvim/index.md) - the Neovim member that hosts AI CLIs in a terminal, the closest counterpart in another editor.
- [Waku](../waku/index.md) - the desktop member driving nine agent CLIs from one timeline.
- [Zed](../zed/index.md) - the editor member whose team developed ACP with Google's.
- [ACP](../../protocols/acp/index.md) - the protocol agent-shell speaks to every agent.
- [Claude Code](../../harnesses/claude-code/index.md) - the harness agent-shell reaches through the claude-code-acp adapter.

## References

- https://raw.githubusercontent.com/xenodium/agent-shell/HEAD/README.org - the README: the agent roster, the FAQ on ACP support and slash commands, MCP configuration, the traffic viewer, related packages, and the MELPA badge
- https://api.github.com/repos/xenodium/agent-shell/contents/agent-shell.el - the package header: the version number, with Emacs 29.1 as the minimum and acp.el and shell-maker as dependencies
- https://github.com/xenodium/agent-shell/blob/main/LICENSE - the GNU General Public License version 3 text, read through the repository's license endpoint on 2026-12-05
- https://api.github.com/repos/xenodium/agent-shell - creation and push dates, the GPL-3.0 license field, 13 open issues and pull requests, and no releases (GitHub API, as of 2027-01-01)
- https://xenodium.com/introducing-agent-shell - the launch post of September 25, 2025, which introduces acp.el and describes ACP as developed between Zed and Google people
- https://melpa.org/#/agent-shell - the MELPA listing the README links as the install source
- https://github.com/xenodium/acp.el - the ACP implementation agent-shell depends on
- https://agentclientprotocol.com - the protocol's site
