---
title: NanoClaw
created: 2026-08-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, assistant-runtimes, personal-assistants, containers, open-source]
readability: 3
audience_notes: >
  Engineers who want a chat-channel personal agent they can fully read and containerize, at the cost of the big sibling's ecosystem.
  Assumes you know what a Linux container is and run at least one model provider.
---

NanoClaw is a MIT-licensed Node.js personal agent (nanocoai) that runs each agent in its own Linux container, born as a 500-line rewrite of the OpenClaw idea that now stands at about 30.9k stars.

**NanoClaw's product is auditability: a codebase small enough to hold in your head and a container wall between the agent and your life, a direct rebuttal of the half-million-line root it responds to.**

## What it is

One process and a handful of files; its author built it because giving "complex software I didn't understand full access to my life" was not acceptable, and the README keeps that argument on page one.
**Agents are sandboxed in Linux containers (Docker on macOS, Linux, WSL2) where bash runs inside the container, not on your host**, and channels arrive as `/add-<channel>` skills that copy one adapter from a long-lived `channels` branch into your own fork rather than compiled into trunk, which ships only the registry, the infrastructure, and a terminal channel, nineteen named in the README as of 2026-12-08: WhatsApp and its Cloud API, Telegram, Discord, Slack, Teams, Mattermost, Signal, iMessage, Matrix, Google Chat, Webex, Linear, GitHub, WeChat, Delta Chat, Dial, Emacs, and email.
It uses Claude Code natively through the Claude Agent SDK, with `/add-codex`, `/add-opencode` (OpenRouter, Google, DeepSeek, and local OpenAI-compatible servers), and `/add-cursor` as drop-in providers picked per agent group, and credentials never sit in the agent: outbound calls route through a credential gateway that injects keys at request time under per-agent policies, OneCLI's Agent Vault by default or Iron Proxy from setup's Advanced screen, behind a provider seam.
Each agent group gets its own container, workspace, memory, and mounts; Slack provisioning gives every agent its own app; scheduled tasks, templates, and a Claude-Code-assisted installer round it out.

## Status

Active and independently credible.
30,940 stars and 12,759 forks as of 2026-10-14 since creation on 2026-01-31, last committed on 2026-12-31 with 1,075 open issues and pull requests (356 of them issues) as of 2027-01-01, the last push on 2027-01-01.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=nanocoai/nanoclaw&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=nanocoai/nanoclaw&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=nanocoai/nanoclaw&type=date&legend=top-left" />
</picture>

The [533-point launch thread](https://news.ycombinator.com/item?id=46850205) pitched it as "Clawdbot in 500 lines of TS with Apple container isolation", followed by a 169-point thread on the move from Apple Containers to Docker and a 112-point thread on adopting the OneCLI Agent Vault.
The versioning moved to calendar dates: v2.4.0 (2026-09-23) was the last of the 2.x line, 2026.10.0 published on 2026-10-09 after two release candidates (rc.1 on 2026-10-04, rc.2 on 2026-10-05), the next line opened as v2026.10.1-rc.1 on 2026-10-20 with rc.2 following on 2026-10-22, and on 2026-11-09 v2026.11.0-beta.1 opened the November line that takes 2026.10.1's place (that line never publishes stable, its two release candidates stay published with everything they brought folded into the beta), with v2026.11.0-beta.2 following on 2026-11-12 and v2026.11.0-beta.3 following on 2026-11-14, the beta channel tracking v2026.11.0 and stable staying on 2026.10.0 until it publishes, with v2026.11.0-beta.4 following on 2026-11-16 and v2026.11.0-rc.1 after it on 2026-11-17, the November line's first release candidate, the build expected to ship as stable unless testing finds a problem, so no more betas come before it publishes, the candidate line advancing through v2026.11.0-rc.2 on 2026-11-18 to v2026.11.0-rc.3 on 2026-11-19 (since rc.2, Linux setup enables systemd lingering without a polkit prompt and setup shows the provider image rebuild), and the line publishing stable as v2026.11.0 on 2026-11-20, ending the 2026.10.0 hold, with `/update-nanoclaw` following published releases instead of the tip of main. The v2026.12.0 line opened as v2026.12.0-beta.1 on 2026-12-23, with stable still on v2026.11.0.
The stable's headline changes are trust moves: each agent group gets only the keys you give it (OneCLI moves to 1.45, and its database gains its own password, which the notes say closes a critical security hole), agents can create other agents from templates, Cursor joins as an agent provider, and eight changes need action from some installs.
The family is real: microclaw (734 stars) describes itself as inspired by NanoClaw, and the prompt-security clawsec suite explicitly covers it.

## Strengths

- The security argument is structural (container isolation) instead of permission-based, the correct default for chat-driven agents.
- Small enough to fork and rework; the README tells you to have Claude Code walk you through the codebase.
- Credential vaulting via OneCLI is a better key model than most of the family.
- Real HN discussion footprint with author follow-through across the container and vault transitions.

## Cautions

- Container requirement means no native Windows and a Docker dependency the single-binary variants skip.
- The fork-and-modify philosophy means your install drifts from trunk by design; updates become your problem.
- The 12.8k forks against a small core team is a lot of divergence for one codebase to carry.
- It inherits the family's provider politics (see the OpenClaw saga) while standardizing on Anthropic's SDK.
- An optional free account now gates conveniences (a managed Slack app per agent, a prebuilt hardened agent image), and setup's default path opens the perks dashboard with yes as the default; setup and uninstall diagnostics go to PostHog under a random install id unless `NANOCLAW_NO_DIAGNOSTICS=1`, while messages, files, and API keys stay off NanoClaw's services by the README's own account.

## Pricing

Free and open source under MIT.
No paid tier; bring your own provider keys or subscriptions.

## Compared to

- [OpenClaw](../openclaw/index.md): the full ecosystem at 13x the code; choose OpenClaw for channels and companions, NanoClaw for trust.
- [ZeroClaw](../zeroclaw/index.md): the Rust single binary; same suspicion of sprawl, different runtime bet.
- [PicoClaw](../picoclaw/index.md): smaller still, but hardware-first rather than isolation-first.

## Bottom line

**Recommended for engineers whose blocker is trusting the software, not lacking features: read it in an afternoon, run it in containers, sleep at night.**
Not for maximum channel breadth or anyone allergic to maintaining a fork.
My disagreeable claim: the container wall matters more than every permission system in the category, and in five years it will be the default all of them converged to.

## Changes

- 2026-08-27 - Created among the four OpenClaw-variant notes, recording the audit-first thesis and the 533-point launch thread.
- 2026-10-06 - Recorded the move to calendar versioning: v2.4.0 (2026-09-23) is the last 2.x release, 2026.10.0 is in release candidates, and updates now follow published releases instead of the tip of main, with refreshed adoption numbers.
- 2026-10-07 - Added the nanocoai/nanoclaw star history chart to the Status section.
- 2026-10-10 - Recorded 2026.10.0 publishing on 2026-10-09, ending the release-candidate period and the 2.4.0 stable hold, with refreshed adoption numbers.
- 2026-10-19 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, docs.nanoclaw.dev, both HN threads, clawsec), v2026.10.0 confirmed still the latest release, and clawsec (now 1.1k stars) confirmed still covering NanoClaw beside OpenClaw, Hermes, and PicoClaw.
- 2026-10-28 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, docs.nanoclaw.dev, both HN threads, clawsec now 1,127 stars), v2026.10.0 confirmed still the latest stable with the v2026.10.1 line still at rc.2, and `/add-cursor` recorded as a fourth drop-in provider skill beside codex, opencode, and ollama.
- 2026-11-01 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, docs.nanoclaw.dev, both HN threads, clawsec), v2026.10.0 (2026-10-09) confirmed still the latest stable with the v2026.10.1 line still at rc.2, the four provider skills and the channel table intact, and the credential sentence corrected to the README's current framing (a pickable credential gateway, setup-installed as OneCLI's Agent Vault behind a provider seam), with refreshed adoption numbers.
- 2026-11-11 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, docs.nanoclaw.dev, both HN threads via Algolia, clawsec), recorded the v2026.11.0 line opening at beta.1 (2026-11-09) in place of v2026.10.1, which never publishes stable, and the four provider skills, the credential-gateway sentence, the channel table, the docs site, and clawsec (1,135 stars) all intact, with refreshed adoption numbers.
- 2026-11-13 - Recorded the November beta line advancing to v2026.11.0-beta.2 (2026-11-12), with refreshed adoption numbers.
- 2026-11-15 - Recorded the November beta line advancing to v2026.11.0-beta.3 (2026-11-14), with refreshed adoption numbers.
- 2026-11-18 - Recorded the November beta line ending: v2026.11.0-beta.4 (2026-11-16) and v2026.11.0-rc.1 (2026-11-17, the first release candidate and the last stop before stable), with refreshed adoption numbers.
- 2026-11-20 - Recorded the November release-candidate line advancing: v2026.11.0-rc.2 (2026-11-18) and v2026.11.0-rc.3 (2026-11-19, since rc.2 Linux setup enables systemd lingering without a polkit prompt and setup shows the provider image rebuild), stable still at 2026.10.0, with refreshed adoption numbers.
- 2026-11-21 - Recorded the November line publishing stable: v2026.11.0 released 2026-11-20, ending the 2026.10.0 hold, with refreshed adoption numbers.
- 2026-11-29 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, docs.nanoclaw.dev, both HN threads via Algolia, clawsec at 1,138 stars still naming NanoClaw), v2026.11.0 (2026-11-20) confirmed still the latest stable with no December line open; corrected the channel list to the README's nineteen `/add-<channel>` skills (Mattermost, Signal, the WhatsApp Cloud API, Delta Chat, Dial, and Emacs added), retired the `/add-ollama-provider` skill the README no longer names (local servers go through `/add-opencode`), recorded Iron Proxy as the pickable alternative gateway, the v2026.11.0 headline changes (per-agent keys on OneCLI 1.45, agents creating agents from templates, Cursor as a provider), and the new account-and-diagnostics surface (a free optional account with perks, PostHog setup diagnostics with `NANOCLAW_NO_DIAGNOSTICS=1`), with refreshed issue counts.
- 2026-12-08 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs through the authenticated API after an anonymous 403, the README, docs.nanoclaw.dev, both HN threads via Algolia, clawsec), v2026.11.0 (2026-11-20) confirmed still the latest stable with no December line open; recorded the README's trunk statement that chat-app adapters live on a long-lived `channels` branch and alternative providers inside their skill's `payload/` folder, with trunk shipping only the registry, the infrastructure, and a terminal channel, and refreshed the open issue count and the last push date.
- 2026-12-09 - Refreshed the open issue count and the last push date; the default branch committed again on 2026-12-08 (v2026.11.0 still the latest release).

- 2026-12-11 - Refreshed the open issue count and the last push date; the default branch has not committed since 2026-12-08 (v2026.11.0 still the latest release).
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, docs.nanoclaw.dev, both HN threads via Algolia at 533 and 169 points, clawsec), v2026.11.0 (2026-11-20) confirmed still the latest stable with no December line open, the nineteen-skill channel list, the trunk statement (chat-app adapters on the `channels` branch, providers in their skill's `payload/` folder), the four provider skills, the credential-gateway sentence, the account-and-diagnostics surface, and clawsec's coverage all intact, and the default branch recorded committed again on 2026-12-11, with refreshed issue counts.

- 2026-12-16 - Refreshed the open issue count and the push dates; the default branch committed again on 2026-12-15 (v2026.11.0 still the latest release).

- 2026-12-18 - Refreshed the open issue count and the last push date; the default branch has not committed since 2026-12-15 (v2026.11.0 still the latest release).
- 2026-12-20 - Refreshed the open issue count and the last push date; the default branch's last commit moved to 2026-12-19 (v2026.11.0 still the latest release).
- 2026-12-23 - Refreshed the open issue count and the last push date (the default branch's last commit still 2026-12-22, v2026.11.0 still the latest release).
- 2026-12-28 - Refreshed the open issue count and the last push date (the default branch's last commit moved to 2026-12-26, v2026.11.0 still the latest release).
- 2026-12-29 - Recorded the v2026.12.0 line opening as v2026.12.0-beta.1 (2026-12-23, stable still on v2026.11.0), and refreshed the open issue count and the last push date (the default branch's last commit moved to 2026-12-28).
- 2026-12-30 - Refreshed the open issue count and the last push date (the default branch's last commit moved to 2026-12-29, v2026.11.0 still the latest stable with the v2026.12.0-beta.1 prerelease still its only member).

- 2027-01-01 - Refreshed the open issue count, the last push date, and the last-committed date (v2026.11.0 still the latest release).

## See also

- [OpenClaw](../openclaw/index.md) - the root it shrinks
- [Assistant Runtimes Feature Matrix](../assistant-runtimes-feature-matrix/index.md) - the family compared
- [ZeroClaw](../zeroclaw/index.md) - the compile-time alternative
- [Paperclip](../../control-planes/paperclip/index.md) - hiring runtimes like this into a company

## References

- https://github.com/nanocoai/nanoclaw - README: philosophy, channels, vault, isolation model
- https://api.github.com/repos/nanocoai/nanoclaw - stars, forks, issues as of 2026-10-10
- https://api.github.com/repos/nanocoai/nanoclaw/releases - v2.4.0 (2026-09-23, the last 2.x release), the 2026.10.0 release candidates (2026-10-04 and 2026-10-05), 2026.10.0 stable (2026-10-09), the v2026.10.1 release candidates (2026-10-20 and 2026-10-22), and v2026.11.0-beta.1 (2026-11-09), the November line opening in place of the never-stabilized v2026.10.1, with v2026.11.0-beta.2 (2026-11-12), beta.3 (2026-11-14), beta.4 (2026-11-16), and v2026.11.0-rc.1 (2026-11-17), rc.2 (2026-11-18), and rc.3 (2026-11-19) following, with v2026.11.0 stable (2026-11-20) closing the line and no December line open as of 2026-11-29
- https://docs.nanoclaw.dev - official documentation
- https://news.ycombinator.com/item?id=46850205 - the 533-point launch thread
- https://news.ycombinator.com/item?id=47113731 - the Apple-Containers-to-Docker move (169 points)
- https://github.com/prompt-security/clawsec - third-party security suite naming the variant family
