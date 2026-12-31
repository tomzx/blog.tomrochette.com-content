---
title: Mysti
created: 2026-12-05
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, surfaces, ai-editors, vscode, agent-hosts, multi-agent]
readability: 3
audience_notes: >
  Developers who want a second coding agent to review or debate the first one's work inside VS Code.
  Assumes you already have a subscription or API key for at least one coding-agent CLI and accept beta software.
---

Mysti is DeepMyst's Apache-2.0 VS Code extension that runs Claude Code, Codex, Gemini CLI, and 13 other agent or endpoint adapters in one conversation with explicit handoffs between them.

## What it is

The pitch is one shared workflow: you address several agents in one message and see who said what, or ask one agent to finish a task and then have another review it with the result as context.
Sixteen provider adapters sit behind it: Claude Code, OpenAI Codex, Google Gemini CLI, GitHub Copilot CLI, Cline, Cursor, OpenClaw, OpenCode, Qwen Code, Hermes, Continue, Kimi Code, Ollama, LocalAI, OpenRouter, and MiniMax, plus a Mysti coordinator that runs through the DeepMyst gateway or a direct OpenRouter key.
Each chat panel keeps its own context (files, selected text, diagnostics, Git context), work that may change the shared workspace runs serially, and an explicit then makes the next assignment wait for a successful result.
Beyond chat it carries Canvas artifacts with live previews, Visual Test for a running app, Brainstorm for decisions, conversation forks and checkpoints, personas and reusable skills, and a Proactive inbox of observed repository changes.
It needs VS Code 1.86 or newer, a trusted local workspace on Windows, macOS, or Linux, and one configured provider, and it installs from the Marketplace or a VSIX.

## Status

**Mysti is active and self-published as a beta: 1,163 stars and 56 forks as of 2026-12-05, six releases since February 2026, 4,662 Marketplace installs as of 2026-12-10, and a 216-point self-submitted launch thread that 39 other accounts joined.**
Created 2025-11-29, pushed 2026-12-01 while main's newest commit is dated 2026-11-10, with 4 open issues, 8 contributors, and 9 watchers as of 2026-12-05.
Six releases run from v0.3.1 (February 18, 2026) and v0.4.0 (March 11) into the 2.0 beta line: v2.0.0-beta.1 (October 3), v2.0.1-beta.2 (November 5), v2.0.2-beta.3 (November 7), and v2.0.3-beta.4 (November 10), whose notes say agents now run natively, with questions answered in the same turn and visible thinking, and that Claude Code and Codex users should update.
The Marketplace listing read 4,697 unique installations as of 2026-12-26, up from 4,688 on 2026-12-20, 4,668 on 2026-12-14, 4,662 on 2026-12-10, and 4,649 on 2026-12-05, with the version figure not re-readable in the December 20 and 26 fetches so the 2.0.3 reading stands dated 2026-12-14.
The project's own production-readiness checklist, updated November 6, 2026, states that Mysti remains a beta and lists its 36 agents-and-runtime cases as not run, with none fully accepted.
On Hacker News the maker's own Show HN of 2025-12-23 read 216 points and 178 descendants as of 2026-12-05, with 40 top-level comments from 39 distinct accounts and only 2 by the submitter, so the discussion is independent even though the post is not; a second self-submitted story of 2026-02-18 read 1 point and 6 comments.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=DeepMyst/Mysti&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=DeepMyst/Mysti&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=DeepMyst/Mysti&type=date&legend=top-left" />
</picture>

## Strengths

- **The handoff is a workflow construct rather than a prompt trick: then makes the next assignment wait for a successful result, so a review agent reads what the first agent actually finished.**
- Sixteen adapters behind one composer, with local endpoints (Ollama, LocalAI) in the same list.
- Its FAQ states the costs plainly: installing Mysti includes no model access, and each provider may bill its own usage on a multi-agent task.
- The production-readiness checklist is public, with a per-area case table, which is more disclosure than most betas ship.

## Cautions

- **It is a beta by its own checklist, and the 2.0 line was cut four times in under six weeks (beta.1 on October 3 to beta.4 on November 10), so expect the release you install to move under you.**
- Work that changes the shared workspace runs serially, so parallel here means parallel reading, not parallel writing.
- The Ollama and LocalAI adapters display tool proposals rather than executing them.
- Prompts and context go to the configured provider, connected DeepMyst features use your account, and telemetry follows VS Code's telemetry setting; local-model chat does not make every connected feature offline.
- The README's catalog does not promise that every provider, version, and account combination passed native acceptance testing.
- The Hacker News footprint is the maker's own submission; the independent part is the replies.

## Pricing

Free and Apache-2.0, with no paid tier of its own.
Provider subscriptions, model access, and API charges are separate, and DeepMyst account requirements apply to the gateway and connected features.

## Compared to

- [agent-shell](../agent-shell/index.md) - the Emacs member hosting 25 agent CLIs over ACP; choose it to stay in buffers, and Mysti for a GUI with debate and handoff flows built in.
- [sidekick.nvim](../sidekick-nvim/index.md) - the Neovim member pairing Copilot suggestions with a CLI terminal; choose it for a light terminal host, and Mysti for multi-agent review.
- [Vibeyard](../vibeyard/index.md) - the desktop IDE member wrapping three agent CLIs behind a kanban; choose it for session management, and Mysti for agents reviewing each other in one conversation.
- [Claudian](../claudian/index.md) - the Obsidian member hosting seven agent CLIs with cross-session messaging; choose it for a notes vault, and Mysti for a code repository.

## Bottom line

Recommended for VS Code users who want one agent to finish work and another to review or challenge it, and who accept beta software.
Not for anyone who needs parallel writes into one workspace, a production-supported release line, or independent reviews before adopting.

## Changes

- 2026-12-05 - Created.
- 2026-12-10 - Rotation re-verification, every cited URL re-fetched live: the release train stands at six releases with v2.0.3-beta.4 (November 10) the newest, the repository still pushed December 1 with 4 open issues (Apache-2.0, not archived), and the Marketplace listing at 4,662 unique installations, up from 4,649 on December 5, still listing version 2.0.3.
- 2026-12-14 - Rotation re-verification, every cited URL re-fetched live: the release train stands at six releases with v2.0.3-beta.4 (November 10) the newest, the repository still pushed December 1 (Apache-2.0, not archived), and the Marketplace listing at 4,668 unique installations, up from 4,662 on December 10, still listing version 2.0.3.
- 2026-12-20 - Rotation re-verification, every cited URL re-fetched live: the release train stands at six releases with v2.0.3-beta.4 (November 10) the newest, the repository still pushed December 1 (Apache-2.0, not archived, 4 open issues), and the Marketplace listing at 4,688 unique installations, up from 4,668 on December 14, with the version figure not re-readable in this fetch so the 2.0.3 reading stands dated.

- 2026-12-26 - Rotation re-verification, every cited URL re-fetched live: the release train stands at six releases with v2.0.3-beta.4 (November 10) the newest, the repository still pushed December 1 (Apache-2.0, not archived, 6 open issues), and the Marketplace listing at 4,697 unique installations, up from 4,688 on December 20, the version figure again not re-readable so the 2.0.3 reading stands dated.

- 2026-12-31 - Rotation re-verification, every cited URL re-fetched live: the repository unchanged since its December 1 push with v2.0.3-beta.4 (November 10) still the newest release.

## See also

- [agent-shell](../agent-shell/index.md) - the Emacs member hosting 25 agent CLIs.
- [sidekick.nvim](../sidekick-nvim/index.md) - the Neovim member hosting AI CLIs in a terminal.
- [Claudian](../claudian/index.md) - the Obsidian member hosting seven agent CLIs with cross-session messaging.
- [Vibeyard](../vibeyard/index.md) - the desktop IDE member wrapping three agent CLIs behind a kanban.
- [Claude Code](../../harnesses/claude-code/index.md) - the harness Mysti drives first.

## References

- https://raw.githubusercontent.com/DeepMyst/Mysti/HEAD/README.md - the README: the workflow pitch, the 16 adapters and coordinator, the serial-workspace and then handoff rules, the FAQ, and the VS Code 1.86 requirement, read 2026-12-05
- https://raw.githubusercontent.com/DeepMyst/Mysti/HEAD/docs/PROVIDERS.md - the provider guide: one configured provider is enough for chat, and collaboration needs each participant configured
- https://raw.githubusercontent.com/DeepMyst/Mysti/HEAD/docs/PRODUCTION_READINESS.md - the November 6, 2026 readiness checklist: it remains a beta, 130 feature cases, the 36 agents-and-runtime cases not run
- https://github.com/DeepMyst/Mysti/blob/main/LICENSE - the Apache License 2.0 text, read through the repository's license endpoint on 2026-12-05
- https://api.github.com/repos/DeepMyst/Mysti - stars, forks, creation and push dates, the Apache-2.0 license field, 4 open issues, and the six releases, read 2026-12-05
- https://github.com/DeepMyst/Mysti/releases/tag/v2.0.3-beta.4 - the November 10, 2026 release notes (agents run natively, questions answered in the same turn, visible thinking)
- https://marketplace.visualstudio.com/items?itemName=DeepMyst.mysti - the Marketplace listing: 4,662 unique installations and version 2.0.3, read 2026-12-10 (4,649 on 2026-12-05), re-fetched 2026-12-14 at 4,668, re-fetched again 2026-12-20 at 4,688 installs (the version figure not re-readable in this fetch, the 2.0.3 reading standing dated 2026-12-14)
- https://www.deepmyst.com - the maker's site, which describes itself as the OS for your infinite workforce
- https://hn.algolia.com/api/v1/search?query=%22mysti%22&hitsPerPage=8 - the quoted search, 19 hits led by the maker's Show HN, fetched 2026-12-05
- https://hn.algolia.com/api/v1/items/46365105 - the launch thread's comment tree: 40 top-level comments from 39 distinct accounts, 2 by the submitter, fetched 2026-12-05
- https://hacker-news.firebaseio.com/v0/item/46365105.json - the launch thread: 216 points and 178 descendants, submitted 2025-12-23
