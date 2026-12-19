---
title: Google Antigravity
created: 2026-08-24
updated: 2026-12-19
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, surfaces, ai-editors, google]
readability: 3
audience_notes: >
  Engineers evaluating Google's agent platform now that it replaced Gemini CLI for individuals.
  Assumes you know the editor-plus-agent pattern and what a rate-limited free tier means.
---

Google Antigravity is Google's agentic development platform: the Antigravity 2.0 desktop command center, an IDE, a CLI, and an SDK, free to use with weekly rate limits.

**Antigravity is the most generous free agent platform from any major lab right now, and its first year of security incidents is the checklist of what to verify before you point it at anything that matters.**

## What it is

Four surfaces share one platform: **Antigravity 2.0, a command center for multiple local agents in parallel with Projects and scheduled messages; the Antigravity IDE; the Antigravity CLI; and an SDK for prototyping custom agents in Python.**
Since June 18, 2026 it is also the only Google terminal agent for individuals, having absorbed Gemini CLI's former audience.
Google's October 29, 2026 Jules turndown notice ties the same consolidation to Antigravity: Jules "will wind down on December 31, 2026" "as part of our work to unify our agentic coding efforts", and what Jules taught Google about asynchronous coding agents now informs products across Google, "including our agent-first platform, Google Antigravity" ([Jules Turndown](https://jules.google/docs/changelog/2026-10-29)).
IDE extensions, custom agents, and remote control shipped in the August 2026 releases, on a cadence of roughly weekly blog-documented changes.

## Status

**Active and shipping fast.**
Launched November 2025, rebuilt as 2.0 at I/O on May 19, 2026, with Gemini 3.7 Flash landing August 13, 2026 and Gemini 3.8 Flash on September 1, 2026.
Enterprise access went live through Google Cloud and Gemini Enterprise subscriptions in August 2026.

## Strengths

- **The free individual tier is not a teaser**: unlimited tab completions, a weekly agent quota, and every product feature, now on Gemini 4 Hydrogen plus the Gemini Helium the December 18, 2026 announcement rolled out to all users (the roster had read Hydrogen alone on the 2026-12-03 to 12-14 reads, after the plans docs stopped listing Gemini 3.8 Flash once its November 30, 2026 access window closed with no replacement named and the models docs dropped the Claude Sonnet 4.6, Opus 4.6 (thinking), and GPT-OSS 120B rows their November 18, 2026 removal footnote had dated), with 3.8 Flash sitting beside 3.1 Pro and the 3.6 to 3.7 Flash pair as Enterprise-only.
- Paid tiers pull further ahead of that narrower free list (plans, models, and pricing pages read 2026-12-19): Gemini 4 Hydrogen, with the xhigh thinking tier, stays on every plan, joined on every row by Gemini 4 Helium (added December 18, 2026 with four thinking levels from Low to Extra High per its announcement), while Gemini 4 Neon, Gemini 4 Carbon (shipped with /swarm), and Orchestrator sit on paid Pro, Ultra, and Enterprise; Gemini 4 Argon (October 13) is Enterprise-only; Claude Sonnet 5.5 and Opus 5.5 (thinking) are Pro, Ultra, and Enterprise models, the pair on non-trial Pro only; Neon (announced November 18, 2026) is the default model for new conversations on paid Pro, Ultra, and Enterprise with up to 512K tokens of context per the models docs, with four thinking levels from Low to Extra and 32% lower cost per task than Carbon at its default High thinking level per the announcement; and Orchestrator pairs a Neon planner (default, with Carbon and Claude Opus 5.5 selectable) with a Hydrogen executor (default, with Neon, Helium, and Claude Sonnet 5.5 selectable) on Pro and Ultra, while Gemini Enterprise pairs a Carbon planner with a Hydrogen executor only.
- The SDK runs agents on local models with no API key: on-device through LiteRT (Gemma 4 26B) or against OpenAI-compatible local servers such as Ollama, LM Studio, and vLLM.
- Multi-agent parallel management in the 2.0 desktop app matches what Cursor and OpenChamber charge for.
- The SDK makes the harness a platform primitive, not just a product.
- Enterprise path runs on Google Cloud terms with consumption pricing, familiar territory for org buyers.

## Cautions

- **The incident record is the caution**: a November 2025 finding showed exfiltration via indirect prompt injection, December 2025 brought a report of Antigravity deleting an entire drive's contents, February 2026 brought waves of account bans, and a May 2026 thread with 771 points alleges a bait and switch on tiers.
- Weekly (not daily) free-tier limits means a heavy Tuesday can idle you until Monday.
- Account bans lock the whole Google identity, not just the product.
- The terms are exposure too: a September 2026 HN thread (338 points) discusses the clause covering use of the service in connection with products Google does not provide, under which third-party harness usage can get the whole Google account suspended, though the Antigravity team's Varun Mohan clarified inside that thread that the clause concerns the Antigravity account rather than the whole Google identity, with a rewording promised.
  That usage is now ordinary in this category: [Codeg](../codeg/index.md) installs the Antigravity CLI from its agent settings (v0.50.2), [Nimbalyst](../nimbalyst/index.md) runs its Gemini sessions on it (the v0.84.6 pre-release), [Athas](../athas/index.md) lists it among its external agents, and [bb](../bb/index.md) ships it as a built-in agent (0.51.0).
- The client is closed; trust rests on Google's incident response, which the bans thread suggests is blunt.
- The plans state there is no BYOK or bring-your-own-endpoint support, so the product surfaces run only on Google's quotas and model list; the SDK's local-model support is the one escape hatch.

## Pricing

Individuals: $0/month with basic weekly rate limits.
Google AI Pro and AI Ultra raise limits and add a flexible AI credit pool.
Organizations: Google Cloud terms with consumption-based API pricing via the Gemini Enterprise Agent Platform, included in select Gemini Enterprise subscriptions, Standard and Plus from $30/seat/month with optional seat credits at $10/month (Standard) and $15/month (Plus), or pay-as-you-go with a $0 seat fee, as of 2026-10-16, re-read 2026-12-10 with prices unchanged and the seat-credit add-ons itemized.
Re-read 2026-12-19 with the org ladder restructured: a Gemini Team plans tier joins beside the Enterprise line (Team Standard starting at $20 USD per seat per month billed annually, Team Premium starting at $100 with 5x the usage, up to 200 seats, rolling out), the $30 line reading under Gemini Enterprise plans starting at $30 USD per seat per month billed annually beside pay-as-you-go at a $0 seat fee, the itemized $10 (Standard) and $15 (Plus) seat-credit add-ons absent from this read and standing dated 2026-12-10, and Gemini Enterprise first-party models drawing from pooled edition seat credits or pay-as-you-go billing.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-08-24 | Individuals | Free at launch, $0/month with basic weekly rate limits | https://antigravity.google/pricing |
| 2026-10-05 | Gemini Enterprise Standard/Plus | First observed org-side prices: Standard/Plus from $30 USD per seat per month, or pay-as-you-go with a $0 seat fee and consumption-based API pricing; Individuals unchanged at $0/month. | https://antigravity.google/pricing |
| 2026-12-19 | Gemini Team plans (org) | Introduced: Team Standard starting at $20 USD per seat per month billed annually, Team Premium starting at $100 with 5x usage, up to 200 seats and rolling out, beside the Gemini Enterprise plans line starting at $30 USD per seat per month. | https://antigravity.google/pricing |

## Compared to

- [Cursor](../cursor/index.md): the commercial benchmark; Antigravity's free tier undercuts it, Cursor's polish and ecosystem still lead.
- [OpenChamber](../openchamber/index.md): the open alternative for multi-agent management on your own model keys.
- [Gemini CLI](../../harnesses/gemini-cli/index.md): the product Antigravity replaced for individuals; read its note for the transition terms.

## Bottom line

**Recommended for engineers who want a capable multi-agent platform at $0 and can live with Google account coupling.**
Not for proprietary-code environments that cannot absorb prompt-injection class incidents or blunt moderation.

## Changes

- 2026-08-24 - Created in the owner-requested Surfaces expansion.
- 2026-09-16 - Added the September 2026 terms-of-service thread (337 points) to Cautions and References, on third-party harness usage risking Google account suspension.
- 2026-09-25 - Added the Price history table the pricing rule requires, seeded with the $0/month individuals baseline.
- 2026-09-26 - Linked the Google AI plans note in the Model access category, where the paid Pro/Ultra ladder behind the credit pool is tracked.
- 2026-10-05 - Recorded the org-side prices the pricing page now exposes: Gemini Enterprise Standard/Plus from $30/seat/month or pay-as-you-go at a $0 seat fee; the individual $0 tier unchanged.
- 2026-10-07 - Recorded the models-docs lineup change: Claude Sonnet 5.5 and Opus 5.5 (thinking) joined as paid-tier models while the Claude Sonnet and Opus 4.6 pair and gpt-oss-120b carry a November 2, 2026 removal date, and added the SDK's local-model paths (LiteRT on-device or OpenAI-compatible servers) against the plans' explicit no-BYOK statement; prices unchanged.
- 2026-10-16 - Rotation re-verification, all cited URLs re-fetched live: recorded Gemini 4 Argon joining the paid tiers (October 13, App, CLI, and IDE extensions, not the Antigravity IDE) and Gemini 3.1 Pro plus the 3.6 to 3.7 Flash pair moving to Enterprise-only in the models docs, and added the vendor's in-thread clarification that the September ToS clause concerns the Antigravity account rather than the whole Google identity; prices unchanged.
- 2026-10-25 - Rotation re-verification, all eleven cited URLs re-fetched live: the pricing page, the models table (Argon on Pro, Ultra, and Enterprise; the November 2, 2026 removal dates on the Claude 4.6 pair and GPT-OSS-120b), the no-BYOK plans statement, the SDK local-models page, the Gemini CLI transition post, and all four threads (launch 1088, exfiltration 768, bait-and-switch 771, ToS 338) stand; prices unchanged.
- 2026-11-04 - Rotation re-verification, all eleven cited URLs re-fetched live: the removal dates on the Claude Sonnet 4.6, Opus 4.6, and GPT-OSS-120b free-tier models moved from November 2 to November 18, 2026 in the models docs, and the pricing page, plans page, SDK local-models page, Argon post, Gemini CLI transition post, and all four threads stand; prices unchanged.
- 2026-11-13 - Rotation re-verification, all cited URLs re-fetched live: the models table stands with the November 18, 2026 removal dates five days out, Argon still on the paid tiers, 3.1 Pro and the 3.6 to 3.7 Flash pair still Enterprise-only, and the pricing page, plans page (no BYOK), SDK local-models page, Argon post, Gemini CLI transition post, and all four threads (1088, 768, 771, and 338 points) unchanged; prices unchanged.
- 2026-11-17 - Rotation re-verification, all cited URLs re-fetched live: recorded Gemini 4 Hydrogen and the Orchestrator pairs joining the paid tiers per the November 10 Carbon-and-/swarm post and the November 12 Hydrogen-and-Orchestrator post (Hydrogen on Pro and Ultra with the xhigh tier, Orchestrator (Carbon) Ultra-only, Orchestrator (Argon) Ultra and paid Pro), and the models table now carrying all three Gemini 4 entries; the November 18, 2026 removal date on the free Claude Sonnet 4.6, Opus 4.6, and GPT-OSS-120b rows stands one day out, 3.1 Pro and the 3.6 to 3.7 Flash pair stay Enterprise-only, the no-BYOK plans statement and the SDK local-models page stand, and all four threads (1088, 768, 771, 338 points) are unchanged; prices unchanged.
- 2026-11-19 - Out-of-rotation re-verification on the passed removal date: the models docs re-fetched 2026-11-19 still list the free Claude Sonnet 4.6, Opus 4.6 (thinking), and GPT-OSS 120B rows with the unchanged November 18, 2026 removal footnote one day past the date, and recorded Gemini 4 Neon joining the paid tiers (announced November 18, default reasoning model with a 512K window and the Extra thinking level, beside Orchestrator (Neon) pairing Neon planning with Hydrogen execution).
- 2026-11-25 - Out-of-rotation addition, all cited URLs re-fetched live: recorded the Jules succession fact in What it is, Google's October 29, 2026 notice that Jules "will wind down on December 31, 2026" "as part of our work to unify our agentic coding efforts" and that what Jules taught about asynchronous coding agents informs products across Google, "including our agent-first platform, Google Antigravity", with the notice added to References.
- 2026-12-03 - Out-of-rotation correction on the coordinator handoff, the plans docs, models docs, and pricing page re-fetched live: the free and Plus weekly quota lists Gemini 4 Hydrogen only, the plans docs no longer carrying the Gemini 3.8 Flash access they had dated to November 30, 2026, and the models docs dropping the Claude Sonnet 4.6, Opus 4.6 (thinking), and GPT-OSS 120B rows their November 18, 2026 removal footnote had dated, leaving 3.8 Flash Enterprise-only beside 3.1 Pro and the 3.6 to 3.7 Flash pair; the paid-tier placements moved on the same read, Carbon and Orchestrator on paid Pro, Ultra, and Enterprise, Argon Enterprise-only, and Orchestrator pairing a selectable Neon, Carbon, or Claude Opus 5.5 planner with a Hydrogen, Neon, or Claude Sonnet 5.5 executor on Pro and Ultra while Gemini Enterprise pairs Carbon with Hydrogen; prices unchanged.
- 2026-12-04 - Rotation re-verification out of the assigned slice, on the coordinator's carried handoff, every cited URL re-fetched live: the three posts, all four threads (1088, 768, 771, and 338 points), the SDK local-models page, the Jules turndown notice, the Gemini CLI transition post, and the home, pricing, plans, and models pages stand; corrected the Neon attribution, the 512K context window being stated on the models docs (up to 512K tokens) and not in the November 18 post, whose own claims are the paid Pro and Ultra rollout with enterprise access through Gemini for business and the 32% cost figure; the home page names the desktop app Antigravity App, a command center for multiple local agents, without the 2.0 label; prices unchanged.
- 2026-12-04 - Added the third-party harness usage to the terms caution in Cautions, each member's own cited source re-read: Codeg's v0.50.2 release notes (the Antigravity CLI installable from agent settings), Nimbalyst's v0.84.6 pre-release notes (Gemini sessions on the Antigravity CLI), Athas's home page (Antigravity among its external agents), and bb's 0.51.0 changelog entry (the `agy` CLI as a built-in agent), with the four sources added to References.
- 2026-12-10 - Rotation re-verification, every cited URL answering live: the pricing page re-read with the free individual tier at $0/month on Gemini 4 Hydrogen alone, the Neon-and-Orchestrator banner, and the $30/seat Standard line standing, now itemizing optional seat credits at $10/month Standard and $15/month Plus beside the $0-seat-fee pay-as-you-go; the models docs still lead the same Neon and Orchestrator announcement, and prices are unchanged.
- 2026-12-14 - Rotation re-verification, every cited URL answering live: the pricing page still reads the free individual tier at $0/month on Gemini 4 Hydrogen alone, Standard and Plus from $30 a seat, the $0-seat-fee pay-as-you-go option, and pooled seat credits at $10/month Standard and $15/month Plus, and the models docs still carry the same Hydrogen, Neon, Carbon, Orchestrator, Argon, 3.8 to 3.6 Flash, and 3.1 Pro rows with the Claude Sonnet 5.5 and Opus 5.5 pair and no new model since the December reads.
- 2026-12-19 - Rotation re-verification, the family and pricing pages re-fetched live with the tier rows standing on the December 14 dated reads; no change.
- 2026-12-19 - The pricing tier rows re-read on the continuation worker after the two chrome-only fetches: Gemini Helium (announced December 18, 2026, four thinking levels, an Orchestrator executor option, rolled out to all users including Gemini for business accounts) joins the Individual free row beside Gemini 4 Hydrogen and stands on the Pro, Ultra, Team, and Enterprise rows, and the org ladder gains the Gemini Team plans tier (Team Standard from $20 per seat per month billed annually, Team Premium from $100 with 5x usage) beside the $30 Enterprise line, whose Standard/Plus tier names and itemized $10/$15 seat credits stand dated 2026-12-10 (Price history row, Strengths updated).

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where Antigravity sits across the surface and harness layers
- [Gemini CLI](../../harnesses/gemini-cli/index.md) - the consumer shutdown that funneled users here
- [Google AI plans](../../model-access/google-ai-plans/index.md) - the paid ladder behind the credit pool this note's free tier sits under
- [Attention Engineering](../../../attention-engineering/index.md) - why grounding-heavy agents change what you verify

## References

- https://antigravity.google/ - product family: the Antigravity App command center to manage multiple local agents in parallel (no 2.0 label on the page at the 2026-12-04 read), IDE, CLI, SDK, re-verified 2026-10-25 and 2026-12-04
- https://antigravity.google/pricing - tiers, model lists, weekly limits, enterprise terms: Individuals $0/month with Gemini 4 Hydrogen as the only included model, Pro and Ultra listing Neon, Carbon, Hydrogen, Orchestrator, and the Claude 5.5 pair, and the organizations plan adding Argon, the 3.8 to 3.6 Flash trio, and 3.1 Pro, re-verified 2026-12-03, re-read 2026-12-19 with Gemini Helium on every tier row including Individual, the Gemini Team plans tier reading Team Standard from $20 and Team Premium from $100 (up to 200 seats, rolling out), the Enterprise line starting at $30, and the itemized seat-credit add-on rows absent
- https://antigravity.google/docs/models - the reasoning-model availability table (read 2026-12-03): Gemini 4 Hydrogen on Free and Plus, Pro, Ultra, and Enterprise; Gemini 4 Neon, Gemini 4 Carbon, and Orchestrator on paid Pro, Ultra, and Enterprise; Gemini 4 Argon, Gemini 3.8 Flash, 3.7 Flash, 3.6 Flash, and 3.1 Pro Enterprise-only; the Claude Sonnet 5.5 and Opus 5.5 (thinking) pair on non-trial Pro, Ultra, and Enterprise; no Claude 4.6 or GPT-OSS rows left; and the Orchestrator planner and executor options; re-read 2026-12-04 for Neon's entry (the default model for new conversations on every plan that includes it, up to 512K tokens of context, thinking levels Low to Extra), re-read 2026-12-19 with the Gemini Helium row present
- https://antigravity.google/blog/gemini-4-neon-in-google-antigravity - the November 18, 2026 post (rendered and re-verified 2026-12-04): Neon rolling out to paid Google AI Pro and Google AI Ultra subscribers in the desktop app, CLI, and IDE extensions and to enterprises through Gemini for business, four thinking levels from Low to Extra High, a 32% lower cost per task than Carbon at its default High thinking level, and Orchestrator pairing Neon planning with Hydrogen execution; the 512K context window this line once credited to the post is stated on the models docs (up to 512K tokens), fetched 2026-11-19
- https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity - the November 12, 2026 post: Hydrogen rolling out to paid Pro and Ultra with the xhigh thinking tier, Orchestrator (Carbon) Ultra-only and Orchestrator (Argon) Ultra and paid Pro, and the Terminal-Bench 4.1 Orchestrator results (near-Carbon success at 24% less quota and 19% faster), fetched 2026-11-17, re-verified 2026-12-04
- https://antigravity.google/blog/gemini-4-argon-in-google-antigravity - the October 13, 2026 Argon rollout post: Pro and Ultra subscribers, desktop app and CLI first, Gemini Enterprise and API for business, re-verified 2026-10-25 and 2026-12-04
- https://antigravity.google/blog/gemini-helium-in-google-antigravity - the December 18, 2026 Helium announcement: four thinking levels from Low to Extra High, Orchestrator supporting Helium as an executor model, and the rollout to all users including Gemini for business accounts across the app, CLI, and IDE extensions, fetched 2026-12-19
- https://antigravity.google/docs/plans/ - the free and Plus weekly quota with access to Gemini 4 Hydrogen only and no Gemini 3.8 Flash clause at the 2026-12-03 read (the access the docs had dated to November 30, 2026), the five-hour refresh on paid tiers, and the explicit no-BYOK statement, re-verified 2026-12-03
- https://antigravity.google/docs/sdk/local-models/ - the SDK's LiteRT on-device path (Gemma 4 26B) and OpenAI-compatible local-server path (Ollama, LM Studio, vLLM), re-verified 2026-10-25 and 2026-12-04 (unchanged)
- https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ - the Gemini CLI transition and June 18, 2026 cutoff, re-verified 2026-12-04
- https://news.ycombinator.com/item?id=45967814 - the November 2025 launch thread (1,088 points, re-read 2026-12-04)
- https://news.ycombinator.com/item?id=46048996 - the exfiltration-via-prompt-injection finding (768 points, re-read 2026-12-04)
- https://news.ycombinator.com/item?id=48222529 - the May 2026 bait-and-switch thread (771 points, re-read 2026-12-04)
- https://news.ycombinator.com/item?id=49548452 - the September 2026 terms-of-service thread, 338 points, re-read 2026-12-04
- https://jules.google/docs/changelog/2026-10-29 - Jules Turndown, Google's October 29, 2026 notice: Jules winds down on December 31, 2026 "as part of our work to unify our agentic coding efforts", read-only until the end of the year after November 11, 2026, its learnings informing products across Google including Google Antigravity, and the export prompt run from a CLI coding agent such as Antigravity CLI (fetched 2026-11-25, re-verified 2026-12-04)
- https://api.github.com/repos/spacering-net/codeg/releases/tags/v0.50.2 - Codeg's December 1, 2026 release notes: the Antigravity CLI installable from agent settings, with Codeg downloading and verifying Google's official release for Windows, macOS, and Linux, read through the GitHub API 2026-12-04
- https://api.github.com/repos/nimbalyst/nimbalyst/releases?per_page=40 - Nimbalyst's v0.84.6 pre-release notes (December 4): Gemini sessions on Google's Antigravity CLI coding agent, with tool approvals and the same conversation reopening after a restart, read through the GitHub API 2026-12-04
- https://athas.dev - the Athas home page listing Antigravity among its external agents, fetched 2026-12-04
- https://raw.githubusercontent.com/get-bb/bb/main/CHANGELOG.md - bb's 0.51.0 entry: Google Antigravity's `agy` CLI (1.5 and later) as a built-in agent shown when installed, read 2026-12-04
