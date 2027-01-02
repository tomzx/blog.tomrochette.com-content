---
title: Codex
created: 2026-08-22
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=x-preview-f-free, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, openai, developer-tools]
readability: 3
audience_notes: >
  Engineers choosing a subscription-backed coding agent who want to know what OpenAI's Codex actually ships today.
  Assumes you have used at least one terminal agent and know what AGENTS.md is.

---

Codex is OpenAI's coding agent: a Rust CLI, an IDE extension, a desktop app, and a cloud service, all included in ChatGPT plans.

**Codex is the only big-lab harness whose Apache-2.0 CLI an individual can still just run, and that matters more day to day than any single feature difference with Claude Code.**

## What it is

Codex is OpenAI's coding agent: an Apache-2.0 Rust CLI that runs locally against your repository with sandboxed permissions, skills, plugins, subagents, and a headless mode for scripts and CI.
The same agent runs in OpenAI's cloud, reachable from the web, the CLI, and GitHub, and an SDK and MCP server expose the harness as a platform.
It is included in ChatGPT plans from the Free tier up (or driven by your API key) and runs OpenAI's current GPT model families.

## Status

**Active.**
Repository pushed 2026-12-28 (GitHub API, as of 2026-12-28).
Latest stable release rust-v0.180.0, published December 23, 2026.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=openai/codex&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=openai/codex&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=openai/codex&type=date&legend=top-left" />
</picture>

## Strengths

- **Open-source CLI you can audit, fork, and drive with an API key**, no subscription required.
- Included from the ChatGPT Free tier upward, so the entry price is zero.
- AGENTS.md is the first-class configuration convention, not a vendor variant.
- Model tiering (Sol/Terra/Luna) makes high-volume work cheaper without changing tools.
- Sandboxing and permission profiles are documented and prominent.

## Cautions

- **API-key mode drops the cloud features** (GitHub code review, Slack integration); those need a ChatGPT plan.
- Usage is metered in shared five-hour windows across ChatGPT and Codex features, and the published per-window message ranges are wide (for example 10-100 local Sol messages on Plus).
- The April 2025 launch drew sharp comparisons: early builds hallucinated docs Claude Code wrote correctly, and the original TypeScript CLI was rough; judge current releases, not that launch thread.
- Skills and plugins are converging on formats every vendor now claims, so expect churn.

## Pricing

**Included in ChatGPT Free**, Go ($8/month), Plus ($20/month), Pro (three tiers at $100, $200, and $500/month, the $500 tier carrying Ultrafast Astra access), Business ($20-25 per user), Enterprise and Edu.
Overage is sold as credits; API-key usage is plain token pricing.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09 | ChatGPT plans | Baseline: included from Free up, Go $8/mo, Plus $20/mo, Pro 5x $100/mo, Pro 20x $200/mo, Business $20-25 per user, Enterprise and Edu custom; overage sold as credits. | [learn.chatgpt.com/docs/pricing](https://learn.chatgpt.com/docs/pricing) |
| 2026-10-03 | Pro | The pricing page now lists Pro as three tiers at $100, $200, and $500 per month, where the note previously carried Pro 5x $100 and Pro 20x $200; the $500 tier is listed with Ultrafast Astra access. | [learn.chatgpt.com/docs/pricing](https://learn.chatgpt.com/docs/pricing) |

## Compared to

- [Claude Code](../claude-code/index.md): deeper orchestration layer, heavier token baseline, closed client; pick Anthropic's stack only if you are all-in on Claude models.
- [Gemini CLI](../gemini-cli/index.md): also Apache-2.0, but Google ended free consumer access in June 2026.
- [OpenCode](../opencode/index.md): provider-neutral and MIT, but no bundled subscription usage.

## Bottom line

**Recommended for anyone already paying for ChatGPT**: it is the subscription-backed harness with the least lock-in.
My own split: work that suits a subscription goes here, metered work goes to aider or OpenCode on my keys.
Not the cheapest path if your usage is light and token-based (aider or OpenCode with your own keys costs less).

## Changes

- 2026-08-22 - Created in the Harnesses category seed.
- 2026-08-23 - Bolded each section's key insight, named the launch-thread referent in the April 2025 caution, and set the updated field.
- 2026-08-26 - Qualified the overbroad only-open-source-CLI thesis to what distinguishes it from Gemini CLI.
- 2026-08-27 - Moved the three doc references to learn.chatgpt.com after the domain migration and reworded a banned-term phrase.
- 2026-09-16 - Refreshed repository scale to about 125k stars, about 19.3k forks, and about 10.8k commits.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-22 - Recorded the GPT-6 family (Astra, Sol, Luna) arriving across ChatGPT plans alongside GPT-5.6 and the October 14, 2026 GPT-5.5 retirement, and refreshed repository scale.
- 2026-09-26 - Linked the ChatGPT plans note in the new Model access category, where the subscription that carries this harness is tracked with its price history.
- 2026-10-03 - Recorded the pricing page listing Pro as three tiers at $100, $200, and $500 per month (previously Pro 5x $100 and Pro 20x $200), with the $500 tier carrying Ultrafast Astra access, and appended the matching Price history row.
- 2026-10-07 - Added the openai/codex star history chart to the Status section.
- 2026-10-08 - Recorded the pricing page listing GPT-6.1 Sol on Plus and Pro for Work and Codex (its credit rate card added alongside), with the GPT-5.5 October 14 retirement reconfirmed.
- 2026-10-17 - Recorded the stable train reaching rust-v0.163.0 (October 15), which added the searchable `/config`, follow-up steering of a responding turn with Code Mode cell interruption, and a configurable leader key, with the v0.164.0 alphas following, and re-verified the ChatGPT pricing page unchanged (Pro still $100/$200/$500 with Ultrafast on the $500 tier).
- 2026-10-25 - Rotation re-verification, every cited reference live, and recorded rust-v0.164.0 as the latest stable (October 23): ten numbered `/presets` slots, inline `/model` and `/permissions` arguments, and Kitty/Sixel image previews in the fullscreen transcript.
- 2026-10-27 - Recorded the v0.165.0 alpha train running (three alphas published October 26 through 27) behind the unchanged rust-v0.164.0 stable.
- 2026-10-28 - Recorded the stable channel promoting rust-v0.165.0 (October 27): the built-in Google Cloud Vertex AI provider, GPT-6.1 Terra in the catalogs, session-picker repository filtering with agent-command-center directory grouping, experimental attached thread forks, and reasoning-effort switching mid-conversation, with the v0.166.0 alpha train already running.
- 2026-11-01 - Recorded the stable channel promoting rust-v0.166.0 (October 29): keyboard-driven transcript selection with integrated search, rendered Markdown in Q&A surfaces, GPT-6.1 Terra across the bundled, Vertex AI, and Bedrock catalogs, `codex queue --resume`, clearer safety-block explanations, and `codex doctor --network-only`.
- 2026-11-06 - Recorded rust-v0.167.0 as the latest stable (November 6): `codex agents --no-daemon`, unread-result markers, draft-keeping backend switching, image attachment previews while composing, Vertex AI setup in TUI onboarding, and opt-in system proxy settings.
- 2026-11-13 - Recorded rust-v0.168.0 as the latest stable (November 13): a Sessions view for browsing model providers and choosing defaults, an opt-in TUI workspace side conversation, audio-recording attachments, opt-in animated GIF generation, tmux passthrough image previews on Ghostty and Kitty, and OSC 777 notifications.
- 2026-11-14 - Recorded rust-v0.169.0 as the latest stable (published later on November 13): multi-tab side chats in the opt-in terminal workspace with saved local side chats reopening after restart, agent-command-center task search by name, prompt preview, or working directory, collapsible turn details in the full-screen transcript, custom model provider creation from the terminal with device-code gateway onboarding, an offline diagnostic-ZIP save, and Cloud connection image sends, model choice, and conversation archive and restore from the terminal.
- 2026-11-19 - Rotation re-verification, re-fetching every cited reference (all live): recorded rust-v0.170.0 as the latest stable (published November 18): WebRTC negotiation for realtime voice calls in the TUI, auto-refreshed OTel exporter auth headers, experimental same-named MCP servers across environments, oversized WebSocket fallback to HTTP, MCP OAuth credential-race fixes, and Cloud reconnection improvements, after the rust-v0.169.1 patch (November 17) that carried no release highlights.
- 2026-11-20 - Recorded rust-v0.171.0 as the latest stable (published November 20): GPT-6.2 Sol and Astra in the catalogs with Sol default, the TUI workspace on by default with document, image, and subagent-transcript previews, composer undo and redo with attachment restoration, `codex exec --remote` against an existing app server, `/rc` and `/remote` device pairing, and custom MCP status lines through `/statusline`, with draft-preservation and approval-race fixes, against the GitHub releases API.
- 2026-11-22 - Recorded the v0.173.0 alpha train running (four alphas published November 20 through 21) behind the unchanged rust-v0.171.0 stable, against the repository's releases feed.
- 2026-11-24 - Recorded rust-v0.172.0 as the latest stable (published November 24): Tab completion of slash-command arguments, thread links followed to saved conversations and nested agents, task-group navigation in the agent command center, lazy startup for optional stdio MCP servers by default, per-tool approval reviewers for connected app tools, Bedrock Runtime selection in app-server setup, and Code Mode on gRPC, with resume-state and streamed provider-error fixes; the alpha feed now carries rust-v0.174.0-alpha.1 and a rust-v0.173.0-alpha.5 cut (both November 24) after the v0.173.0 alphas ran alpha.1 through alpha.4 on November 20 through 21, with no v0.173.0 stable on the feed, against the GitHub releases API.
- 2026-11-27 - Recorded main's unreleased TUI batch since rust-v0.172.0 (as of November 27: `/diff` in a sidebar tab, inline local Markdown images, side chats in scrollback mode, highlighted file line ranges, and MCP startup off the working indicator), per the default branch's merge titles.
- 2026-11-29 - Rotation re-verification, re-fetching every cited reference (all live): the alpha feed at rust-v0.174.0-alpha.9 (published November 27) with rust-v0.172.0 still the latest stable, and main's unreleased sandbox-hardening batch since (a resolved filesystem policy before probing Bubblewrap, declared permissions in Windows sandboxes, Linux restrictions across writable symlink aliases, sealed synthetic mounts, and thread permissions in the TUI status), per the default branch's merge titles and the GitHub releases feed.
- 2026-12-08 - Recorded the stable rust-v0.174.0 release (published December 4, after the alpha feed's rust-v0.174.0-alpha.9): Cloud chats started with `codex --cloud` or reopened with `codex resume --cloud`, local and connected Cloud tasks browsed together in the Agent Command Center, `/diff` reviewed beside the chat with file citations highlighted, and reasoning summaries chosen under Sessions in `/config`; the alpha feed now at rust-v0.176.0-alpha.40 (published December 8), with still no newer stable.
- 2026-12-09 - Recorded the stable rust-v0.175.0 release (published December 9): Cloud tasks run from scripts through `codex exec --cloud`, with existing Cloud threads resumable and results streamed as JSON (#65586), `/diff` showing staged, unstaged, and untracked changes across the whole worktree even from a subdirectory (#65094, #65211), a `tui.max_conversation_width` config key for wide terminals (#65216), Unicode keyboard shortcuts configurable in the shortcut guide (#65112, #65176), custom model providers' rate limits visible in `/status` (#65091), and Agent Plugins declaring hooks in `plugin.json` through the existing approval flow (#65316), with fixes keeping the TUI responsive over Windows clipboard image pastes in WSL and restoring Ctrl+C and Ctrl+D on non-ASCII keyboard layouts; the alpha feed moved to rust-v0.177.0-alpha.1 (published December 9) past rust-v0.176.0-alpha.45, against the GitHub releases API.
- 2026-12-11 - Recorded the stable chain reaching rust-v0.177.1 (published December 11, after rust-v0.176.0 on December 10 and rust-v0.177.0 and rust-v0.176.1 the same day, with the alpha feed at rust-v0.178.0-alpha.3): rust-v0.176.0 sends approval requests directly to you by default with automatic review still available through `approvals_reviewer`, adds searching archived chats from the Agents overview with `R` restoring them, pasting multiple image files at once with transcript-pager viewing, and `config_tools` editing and approving reasoning-effort and subagent limits for the session or as defaults; rust-v0.177.0 adds searching installed ChatGPT plugins with `/plugins` in Cloud with mention autocomplete, switching between conversations, side chats, and Command Center tasks while preserving live output and editor state, numeric Vim counts like `3w` and `2dd` with new `P`, `X`, and `S` bindings, automation review cards in Dot conversations, and OpenTelemetry export through a managed gateway; the two December 11 patches carry compare-only bodies (rust-v0.176.1 preserving baseline x86-64 compatibility for Linux musl releases, #66998, and rust-v0.177.1 improving context-token estimates for inline audio and hiding the safety-buffering UI when the server releases buffering), read through the compare API; the default branch pushed 2026-12-12.
- 2026-12-12 - Recorded the stable rust-v0.177.3 (published December 11, with no rust-v0.177.2 on the feed): GPT-6.3 Astra as the default model in the bundled catalog and available on Amazon Bedrock and Google Vertex AI, hiding the unsupported Persistent reasoning options on Bedrock and Vertex AI and Fast mode on Vertex AI (#67276); the default branch pushed 2026-12-12, against the GitHub releases API.
- 2026-12-13 - Recorded the stable rust-v0.177.4 (published December 12, with the alpha feed running to rust-v0.178.0-alpha.5): stopping composer predictions from inheriting the source turn's access program, which could fail after a completed standard turn when model discovery changed after startup or the prediction used a different model, read through the compare API since the release body carries only the changelog link; the default branch pushed 2026-12-13, against the GitHub releases API.
- 2026-12-15 - Rotation re-verification, re-fetching every cited reference (all live): swept the Status train sentence's opening claim, which still named rust-v0.172.0 the latest stable while the paragraph's own chain already carried rust-v0.177.4 as the newest, refreshed the repository reference annotation, and read the default branch pushed 2026-12-15 with rust-v0.177.4 still the newest release, against the GitHub API.
- 2026-12-17 - Recorded the stable rust-v0.178.0 (published December 15, the npm latest re-read this run at 0.178.0 with the alpha dist-tag at 0.180.0-alpha.2): new chats defaulting to GPT-6.3 Astra for eligible consumer and business accounts with no model configured (Try in this thread switching without changing the saved default), and `/goal` runnable on its own before the task with `/persistent` toggling Persistent mode, with the alpha feed running rust-v0.179.0-alpha.3 and alpha.4 (December 15), rust-v0.179.0-alpha.5 and rust-v0.180.0-alpha.2 (December 16), and rust-v0.179.0-alpha.5.1 (December 17); swept the Status train head from rust-v0.177.4 and the alpha-feed clause, the push date moved to 2026-12-17, against the GitHub releases API and npm's dist-tags endpoint.
- 2026-12-18 - Recorded the stable rust-v0.179.0 (published December 17) with the rust-v0.180.0-alpha.2 through alpha.5 prerelease burst (December 16-18) beside it: a focus mode (Ctrl+X then o) hiding both sidebars and focusing the conversation without losing the draft, and Vim-style motions copying transcript text, against the GitHub releases API.
- 2026-12-22 - Recorded the alpha burst running from rust-v0.180.0-alpha.7 through alpha.24 (published December 18-22, with alpha.6, alpha.9 through alpha.11, and alpha.17 absent from the feed), the stable rust-v0.179.0 unmoved with the alpha clause in Status swept from its alpha.2 head, and the repository pushed 2026-12-22, against the GitHub releases API.
- 2026-12-23 - Recorded the stable rust-v0.180.0 (published December 23, promoting the alpha.7 through alpha.24 burst the previous bullet recorded): `--effort` setting reasoning effort in `codex exec` and `codex review` with local runs taking `--verbosity` and `--reasoning-summary`, and local `codex exec` commands controlling service tier, approval reviewer, web search, and memory reads; the rust-v0.181.0-alpha.2 through alpha.6 burst (published December 22-23, bodies bare) running beside it with the repository pushed 2026-12-23, against the GitHub releases API.
- 2026-12-25 - Recorded the alpha burst continuing through rust-v0.181.0-alpha.22 (published December 25) past the recorded alpha.6 head, bodies bare, with the stable rust-v0.180.0 unmoved and the repository pushed 2026-12-25, against the GitHub releases API.
- 2026-12-27 - Recorded the alpha burst continuing through rust-v0.181.0-alpha.27 (published December 27, alpha.23 on December 26 and alpha.24 through alpha.27 on December 27) past the recorded alpha.22, bodies bare, with the stable rust-v0.180.0 unmoved and the repository pushed 2026-12-27, against the GitHub releases API.
- 2026-12-28 - Recorded the alpha burst continuing through rust-v0.181.0-alpha.33 (published December 28, alpha.28 through alpha.32 landing December 27) past the recorded alpha.27, with the stable rust-v0.180.0 unmoved and the repository pushed 2026-12-28, against the GitHub releases API.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the command enumerations and the model-rollout history; the facts and the references that still ground claims are unchanged.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - Codex's place in the four-layer map
- [Managing Many Concurrent LLM Agent Sessions](../../../managing-many-llm-agent-sessions/index.md) - what running Codex plus siblings in parallel looks like
- [my-ai-workflow](../../../my-ai-workflow/index.md) - a practitioner's harness rotation that includes Codex
- [Claude Code](../claude-code/index.md) - the direct subscription-first rival
- [ChatGPT plans](../../model-access/chatgpt-plans/index.md) - the subscriptions that carry Codex, with their published limits and credit rates

## References

- https://learn.chatgpt.com/docs - product overview and surfaces
- https://learn.chatgpt.com/docs/codex/cli - CLI features, plugins, review, exec
- https://learn.chatgpt.com/docs/pricing - plans, usage windows, credit rate card, GPT-6 rollout, the GPT-5.5 retirement date, and the Pro tier ladder at $100, $200, and $500, as of 2026-10-17 (re-verified unchanged 2026-11-19)
- https://github.com/openai/codex - Apache-2.0 license and push activity (GitHub API, as of 2026-12-28: pushed 2026-12-28, rust-v0.180.0 the newest stable)
- https://news.ycombinator.com/item?id=43708025 - launch discussion with early critical comparisons
- https://github.com/openai/codex/compare/rust-v0.176.0...rust-v0.176.1 - compare read December 11, 2026 for the compare-only rust-v0.176.1 patch body (baseline x86-64 compatibility preserved for Linux musl releases)
- https://github.com/openai/codex/compare/rust-v0.177.0...rust-v0.177.1 - compare read December 11, 2026 for the compare-only rust-v0.177.1 patch body (inline-audio context-token estimates, safety-buffering UI hidden once the server releases buffering)
