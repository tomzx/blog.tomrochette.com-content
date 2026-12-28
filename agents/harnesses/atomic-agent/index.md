---
title: Atomic Agent
created: 2026-10-10
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, harnesses, local-first, llama-cpp, open-source]
readability: 3
audience_notes: >
  Engineers who want a coding-and-desktop agent that runs a small local model through long multi-step work on consumer hardware.
  Assumes you know what llama.cpp, quantization, and MCP are.
---

Atomic Agent is an MIT local-first agent (TUI, CLI, and a Tauri desktop shell) that runs open-weight models through its own TurboQuant llama.cpp fork and drives your browser, files, shell, git, and MCP tools with the control loop and all state on your machine.

**The bet is that small quantized models stay useful for long, tool-heavy work if the harness does the engineering: grammar-constrained (GBNF) tool calls, a byte-stable prompt prefix for KV-cache reuse, a bounded context tail, and externalized state, so a 9B model clears half of GAIA Level 1 through the loop rather than the model.**

## What it is

A developer-preview Node.js/TypeScript agent installed by curl script with self-update and a documented uninstall flow, released under MIT (v0.6.7 on 2026-10-07, plus a first desktop-v0.0.1 Tauri build the same day).
One inference produces a JSON array of tool calls (grammar-constrained on a local llama-server), independent reads run in parallel, risky actions ask first, and long jobs continue past 25-step checkpoints to a 1,000-step or 2-hour ceiling.
The maker maintains a TurboQuant llama.cpp fork (claiming up to roughly 6.4x KV-cache compression versus F16; the README dropped the 30-50 percent throughput-gain-from-speculative-decoding figure it carried when this note was written, per the 2026-12-19 re-read) and a managed mode that downloads and runs the backend for you.
Surfaces go beyond the terminal: an HTTP API whose `/v1/chat/completions` maps one request to one full macro-turn, a Tauri sidecar for embedding, Telegram and Discord bots with approval buttons, and Fusion mode where one model plans and a pool of throwaway workers executes via `fusion.delegate` (workers cannot delegate, reach you, schedule tasks, or write memory).
It imports skills, memory, sessions, and (opt-in) keys from Claude Code, Codex, Pi, Oh My Pi, Hermes, and OpenClaw.

## Status

Active and quick-growing: 3,328 stars and 273 forks as of 2026-10-15, created 2026-04-21, pushed 2026-12-18 (GitHub API, as of 2026-12-19), with a release train that has accelerated from weekly to near-daily (v0.12.0 on December 8 with desktop-v0.0.14, which fixes engine installs that failed with a 404, gets ready for Qwen 4, adds a version switcher for regenerated answers, starts new installs on a small local model, closes more ways for a hostile repo or page to bypass the guards, asks before the first Ctrl+C stops a reply (`[1] confirm abort`, with double-Ctrl+C still quitting and approval prompts still stopping at once), and applies model or provider switches from the next message, after v0.11.1 on December 2 with desktop-v0.0.13, a small fix release where the Logbook's exclude and title-only app lists refuse more than 50 apps or a name over 200 characters and live model lists such as Groq and Cerebras show only chat models, after v0.11.0 on December 1 with desktop-v0.0.12, adding Fusion roles on one provider, safer uploads and password prompts, Linear without a public address, more ways to launch other CLIs, a Linux Docker fix for Safe Mode, and config version 80 where local models use their authors' recommended sampling by default, after v0.10.0 on November 27 with desktop-v0.0.11, where commands that send data to a host nobody approved in the chat ask first in every mode including bypass, reading `~/.ssh`, `~/.aws`, gcloud keys, or `.netrc` asks even in bypass mode, the SessionStart, UserPromptSubmit, Stop, and PreCompact hooks now run instead of being read and ignored, and the desktop adds Sign in with ChatGPT without a terminal, a task board, a Trash for chats, chat-only or files-only rollback, and meeting recording, after v0.9.0 on November 26 with desktop-v0.0.10, where `atag serve` always needs an API key (one is made and saved to `~/.atomic-agent/serve-api.key` on first run), the agent learns skills by itself on by default (`/learn` lists every change and `/learn undo <id>` takes one back), a Privacy Shield (off by default) swaps emails, phone and card numbers, IBANs, and keys for placeholders before a request reaches a cloud model, an opt-in Safe Mode sandbox (`ATOMIC_AGENT_SANDBOX=workspace`, bwrap on macOS and Linux, no network unless `ATOMIC_AGENT_SANDBOX_NETWORK=on`) confines shell commands and local MCP servers, an admin `policy.json` can allow, ask, or deny shell, edits, web, skills, and MCP servers, `http.urlDataGuard` asks before links carry data out, and the desktop adds a mini chat on ⌘⇧Space, dictation into any app, @ files, recipes, My files, and per-project chats that split into up to three worker chats, after v0.8.0 on November 17 with desktop-v0.0.9, the connections release, whose browser sign-in adds MCP servers without key copying over a starter catalog with per-server request scopes, whose `atag mcp-server` shares memory and skills with Claude Code, Codex, or Cursor read-only, and which adds an offline mode where nothing leaves the machine but the local model, incognito chats, keychain-held keys, and project-keeping imports with Claude-app and Atomic-Agent sources, v0.7.0 on November 9 with desktop-v0.0.8, the Overnight release, where `atomic-agent overnight "<task>"` runs one long unattended job under a `--budget` dollar cap and an `--hours` time cap (8 by default, up to 24) while you sleep, approvals queue into the desktop app, and a corner card shows running time and spend, v0.6.8 on October 13, v0.6.9 on October 15 with desktop-v0.0.3, which merged the two surfaces onto one setup: the desktop app now shares the terminal agent's `~/.atomic-agent` folder for chats, memory, skills, keys, and settings, both can run at once without killing each other's local model, scheduled tasks fire once whichever app started first, and `atomic-agent import atomic-desktop` migrates old desktop data, v0.6.10 on October 21 with desktop-v0.0.4, which added a Studio of image and video pages to the desktop app plus an `image.generate` tool that draws through OpenRouter and saves into the working folder, and v0.6.11 on October 24 with desktop-v0.0.5, an approvals-and-safety release that shows multi-line commands line by line in the approval prompt with shell-accurate argument quoting, and v0.6.12 on October 27 with desktop-v0.0.6, which shipped Linux packages (apt, dnf, and AUR) from a signed repository so updates ride the system package manager, let model switching happen without restarts, and added a setup doctor and remote use, and v0.6.13 on October 28 with desktop-v0.0.7, which taught the agent to run the setup steps that need no input itself (approved commands like `brew install` run directly, while steps needing you, a browser sign-in or a password, are handed back, and long-running commands such as dev servers start in the background with readable output) and gave the desktop app a files-beside-chat side panel, rendered tables and screenshots in the conversation, one-time folder-trust prompts, and per-project Claude Code chat imports) and a developer-preview warning that APIs and behavior are still moving.
The product site's FAQ discloses NVIDIA Inception membership accepted in August 2026, and is explicit that Inception takes no equity and involves no funding, so the backing signal stays self-funded with program-side resources and credits.
The headline benchmark is self-run: on the public GAIA validation Level 1 split (53 tasks), Atomic Agent scored 69.8% (37/53) against Hermes at 58.5%, both driving the same local `qwen-3.6-35b-a3b` on one M4 Max with the same step budget, with per-task matrices, NDJSON traces, and logs published on the release tag; a model-scaling table shows 52.8% at 9B and 45.3% at 12B on the same split.
No independent reproduction exists, and a Hacker News search finds no thread about the project as of 2026-11-06 (every hit concerns the unrelated Atomic Agents framework), so the adoption evidence is the star curve and the published artifacts, not independent technical discussion.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=AtomicBot-ai/atomic-agent&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=AtomicBot-ai/atomic-agent&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=AtomicBot-ai/atomic-agent&type=date&legend=top-left" />
</picture>

## Strengths

- The most complete local-model engineering in this section: grammar-constrained tool calls, cache-friendly prompt stability, and a compression step are aimed squarely at the failure modes of small models on long tasks.
- Fusion is a pragmatic subagent story: a planner delegates wide reads and drafts to disposable workers and merges the results, with the orchestrator barred from mutating tools.
- The vendor-run benchmark publishes its artifacts (matrices, traces, logs on the release tag) and holds the model and hardware constant against a named rival, which is better evidence practice than most self-reports.
- Full desktop tool surface with approval gating on every dangerous action, plus verify checks that never report an unchecked file as passing.

## Cautions

- Developer preview: the README says APIs, commands, config, and behavior are still moving, so any integration should pin a release.
- The benchmark is vendor-run on one model, one machine, and one 53-task split, and the loser (Hermes) is also the comparison the vendor chose; treat 69.8% as a reproducible claim, not an independent one.
- The ecosystem around the agent is broad consumer surface (Atomic Mail, Atomic Chat, Atomic Wallet, Sigma Browser, Atomic VPN on the vendor site), which is an odd neighborhood for a dev tool and worth factoring into trust.
- Category adjacency: Telegram and Discord channels plus ClawHub skill installs overlap the assistant-runtimes family, so teams should decide whether they want a harness that answers your phone.

## Pricing

Free, MIT, with no paid tier recorded as of 2026-10-10: local models cost nothing, and cloud models bill your own provider keys, including Claude Code and OpenAI Codex subscriptions driven through their signed-in CLIs.

## Compared to

- [Ante](../ante/index.md): the other embedded-llama.cpp bet, roughly 15MB with the engine inside the binary; choose Ante for footprint, Atomic Agent for the fuller tool surface and Fusion.
- [Hermes](../../assistant-runtimes/hermes/index.md): the rival it benchmarks against, a much larger assistant runtime with a learning loop; choose Hermes for channels and self-improvement, Atomic Agent for a local coding-and-desktop agent under your keys.
- [Nanocoder](../nanocoder/index.md): the community-built local-first harness; Nanocoder has the wider documented local-engine list, Atomic Agent ships the deeper local-inference engineering.

## Bottom line

**Recommended for running actual work on small local models, where the harness-side engineering (GBNF calls, cache-stable prompts, externalized memory) is the difference between a demo and a workday.**
Not for anyone needing a stable API contract today (developer preview), and not for teams who want independently reproduced benchmark numbers before adopting.

## Changes

- 2026-10-10 - Created from the harnesses resolution pass (two of three category workers placed it here); the assistant-runtimes adjacency (chat channels, ClawHub skills) is recorded in the cautions.
- 2026-10-13 - Corrected the star-history chart markup: the light source and fallback image dropped the dark-theme parameter to match the canonical chart block.
- 2026-10-17 - Recorded the v0.6.9 release (published October 15) with the desktop-v0.0.3 build: one `~/.atomic-agent` setup shared between the terminal and desktop surfaces, concurrent running with shared local models, deduplicated scheduled tasks, and an `atomic-agent import atomic-desktop` migration path.
- 2026-10-24 - Recorded the v0.6.10 release (published October 21) with the desktop-v0.0.4 build: a Studio group of image and video pages in the desktop app and an `image.generate` tool drawing through OpenRouter with up to four pictures per call.
- 2026-10-25 - Recorded the v0.6.11 release (October 24) with desktop-v0.0.5: multi-line commands shown line by line in the approval prompt with shell-accurate argument quoting, in an approvals-and-safety-focused patch.
- 2026-10-28 - Recorded the v0.6.12 release (October 27) with desktop-v0.0.6: Linux packages (apt, dnf, and AUR) from a signed repository, model switching without restarts, a setup doctor, and remote use.
- 2026-10-29 - Recorded the v0.6.13 release (October 28) with desktop-v0.0.7: the agent now runs approved no-input setup steps itself (from `brew install` to backgrounded dev servers with readable output) and hands back only the steps needing a human, while the desktop app gained a files-beside-chat side panel, rendered tables and screenshots, one-time folder-trust prompts, and per-project Claude Code chat imports.
- 2026-11-06 - Rotation re-verification, re-fetching every cited reference (all live): recorded the NVIDIA Inception membership (accepted August 2026, no equity or funding) disclosed on the product site FAQ, and re-checked the no-HN-thread claim against the current search results (all hits concern the unrelated Atomic Agents framework).
- 2026-11-13 - Rotation re-verification, re-fetching every cited reference (all live): refreshed the push date to 2026-11-12 and the releases reference to v0.7.0 with desktop-v0.0.8 (published November 9), re-checked the GAIA experiment page and the product site unchanged, and re-checked the no-HN-thread claim (all hits still the unrelated Atomic Agents framework).
- 2026-11-17 - Rotation re-verification, re-fetching every cited reference (all live): refreshed the push date to 2026-11-17, with v0.7.0 and desktop-v0.0.8 still the newest published releases (the default branch's release-v0.8.0 commit has no published release yet).
- 2026-11-19 - Recorded the v0.8.0 release (published November 17, with desktop-v0.0.9), the release-named commit from 2026-11-17 now published on the feed: browser sign-in for MCP servers with a starter catalog and per-server request scopes, atag mcp-server exposing memory and skills to Claude Code, Codex, and Cursor read-only, an offline mode, incognito chats, keychain-held keys, and imports that keep each chat in its project with Claude-app and Atomic-Agent sources; refreshed the push date to 2026-11-18.
- 2026-11-27 - Rotation re-verification, re-fetching every cited reference (all live): recorded the v0.9.0 release.
- 2026-11-27 - Recorded the v0.9.0 release (published November 26, with desktop-v0.0.10): `atag serve` always needs an API key, self-learning skills on by default with `/learn`, the Privacy Shield placeholder pass over private data sent to cloud models, an opt-in Safe Mode sandbox through `ATOMIC_AGENT_SANDBOX=workspace`, an admin `policy.json`, `http.urlDataGuard`, and the desktop's mini chat, dictation, @ files, recipes, My files, and project chats; refreshed the push date to 2026-11-27, against the GitHub releases API.
- 2026-11-29 - Recorded the v0.10.0 release (published November 27, with desktop-v0.0.11): new-host uploads ask in every mode, key reads ask even in bypass mode, four hook events now run, and the desktop's ChatGPT sign-in, task board, chat Trash, selective rollback, and meeting notes; repaired two 2026-11-27 bullets that had been fused on one line, against the GitHub releases API.
- 2026-12-03 - Recorded v0.11.0 (published December 1, with desktop-v0.0.12: Fusion roles on one provider, safer uploads and password prompts, Linear without a public address, more ways to launch other CLIs, a Safe Mode fix on Linux with Docker, and config version 80 putting local models on their authors' recommended sampling) and v0.11.1 (published December 2, with desktop-v0.0.13: Logbook app lists capped at 50 apps and 200-character names, and live model lists limited to chat models); refreshed the push date to 2026-12-02, against the GitHub releases API.
- 2026-12-05 - Refreshed the push date to 2026-12-04 (the default branch's HEAD commit), with v0.11.1 (published December 2) still the newest release on the feed, against the GitHub API.
- 2026-12-07 - Refreshed the push date to 2026-12-07 (GitHub API), with v0.11.1 still the newest release on the feed.
- 2026-12-09 - Recorded the v0.12.0 release (published December 8, with desktop-v0.0.14): engine installs that failed with a 404 fixed, Qwen 4 readiness, a version switcher for regenerated answers, new installs starting on a small local model, more hostile-repo and hostile-page guard bypasses closed, Ctrl+C during a reply asking first, and mid-turn model or provider switches applying from the next message; refreshed the push date to 2026-12-08, against the GitHub releases API.

- 2026-12-13 - Rotation re-verification, re-fetching every cited reference (all live, the two api.github.com references re-read through the authenticated API): leveled the Status push claim to 2026-12-09 (the 2026-12-08 reading predating the day's final push), swept the releases reference annotation from its stale v0.8.0 head to the v0.12.0 train Status already carried, and re-ran the HN community-footprint search (27 hits, all other Atomic Agents projects, none this one), against the GitHub API and the Algolia API.
- 2026-12-19 - Rotation re-verification, re-fetching every cited reference (all live, the api.github.com references re-read through the authenticated API): the release record re-read at v0.12.0 and desktop-v0.0.14 (published December 8) still the newest with the pushed date still 2026-12-18, the GAIA experiment figures (69.8 percent at 37/53, the 52.8 and 45.3 scaling rows), the site's Inception disclosure, and the no-HN-thread search re-confirmed, and the README's TurboQuant claims corrected for the dropped 30-50 percent throughput-gain figure, against the GitHub API and the cited pages.
- 2026-12-25 - Rotation re-verification, re-fetching every cited reference (all live, the api.github.com references re-read through the authenticated API): v0.12.0 and desktop-v0.0.14 (published December 8) still the newest releases with the pushed date still 2026-12-18, the README re-read with its GAIA 69.8 percent badge and no 30-50 percent throughput figure, the product site re-read carrying the TurboQuant and Inception banners, and the no-HN-thread search re-run with every hit still an unrelated Atomic Agents project, against the GitHub API, the README, the product site, and the Algolia API.
- 2026-12-28 - Rotation re-verification, re-fetching every cited reference (all live): the releases feed unchanged with v0.12.0 and desktop-v0.0.14 (December 8) still the newest tags and the repository pushed 2026-12-18, the README TurboQuant claims and the site GAIA banner (69.8 percent, Hermes 58.5 percent) re-read intact, and the community-footprint search re-run still returning no thread for this project, against the GitHub API and the fetched pages.

## See also

- [Ante](../ante/index.md) - the minimal embedded-llama.cpp contrast
- [Hermes](../../assistant-runtimes/hermes/index.md) - the benchmarked rival across the category line
- [Nanocoder](../nanocoder/index.md) - the other community local-first harness
- [Harness Feature Matrix](../harness-feature-matrix/index.md) - the category comparison this note joins
- [FrontierHarness Eval](../../evaluation-review/frontierharness-eval/index.md) - the independent harness benchmark to read before believing any vendor self-report

## References

- https://github.com/AtomicBot-ai/atomic-agent - repository: README, architecture, tool surface, license
- https://api.github.com/repos/AtomicBot-ai/atomic-agent - stars, forks, issues, creation and push dates as of 2026-11-17; re-read through the authenticated API 2026-12-28 (pushed 2026-12-18, v0.12.0 still the newest release)
- https://api.github.com/repos/AtomicBot-ai/atomic-agent/releases - v0.12.0 and desktop-v0.0.14 published 2026-12-08; v0.11.1 and desktop-v0.0.13 published 2026-12-02; v0.11.0 published 2026-12-01 (re-verified via the GitHub API 2026-12-28, the annotation swept from its stale v0.8.0 head)
- https://atomicagent.io - product site: installer, benchmark banner, and the consumer-ecosystem surface
- https://raw.githubusercontent.com/AtomicBot-ai/atomic-agent/main/eval-agents/docs/GAIA-L1-EXPERIMENT.md - the benchmark write-up: environment, dataset, and artifact publication
- https://raw.githubusercontent.com/AtomicBot-ai/atomic-agent/main/README.md - the full README: loop design, TurboQuant claims, import matrix, privacy and egress
- https://hn.algolia.com/api/v1/search?query=atomic-agent&hitsPerPage=5 - the no-thread community-footprint check as of 2026-10-10, re-run 2026-12-13 with the 27 hits all naming other Atomic Agents projects, none this one, and again 2026-12-28 with the same result
