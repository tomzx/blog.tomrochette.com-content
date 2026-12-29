---
title: Mario Zechner
created: 2026-09-24
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, people, publications, developer, coding-agents, open-source, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers building or choosing a coding agent who want the strongest minimalist argument against feature sprawl.
  Assumes you know what MCP, system prompts, and agent harnesses are.
---

Mario Zechner is the creator of pi, the minimal self-extensible coding agent he took with him to Earendil in April 2026, and a two-decade open-source game-tools developer who writes long, argumentative technical posts at mariozechner.at.

**He is the sharpest contrarian voice in harness design, arguing in public and in code that most agent features are baggage rather than progress, which makes his posts required reading for harness builders and his governance style the part you accept or reject.**

## What it is

An Austrian (Graz-based) developer, coach, and angel investor who created libgdx, the most used Java game framework of the Android era (25.4k stars on GitHub as of 2026-09-24), handed it to contributors in 2016, and lived through the RoboVM acquisition that turned closed-source under Xamarin.
His current work is pi, formerly badlogic/pi-mono, now earendil-works/pi: an MIT-licensed TypeScript toolkit (unified LLM API, agent loop, TUI, coding agent CLI) whose flagship philosophy is a system prompt under 1,000 tokens, four tools, YOLO-by-default permissions, and deliberate refusal to ship MCP, plan mode, todos, or subagents.
The MCP refusal has since softened into mediation: the v0.99.0 release (2026-09-29) shipped codemode, tool search, and MCP support as built-in extensions, with MCP tools hidden behind codemode exposure and a one-line system prompt section instead of declared to the model.
He documents every refusal in long posts with benchmarks, most notably the November 2025 "What I learned building an opinionated and minimal coding agent" and the November 2025 anti-MCP essay showing a 225-token CLI toolset replacing a 13.7k-token MCP server.
Since April 2026 pi is owned by Earendil with him at the helm, planned as three tiers: MIT core forever, Fair Source value-adds (shipped as the paid Radius memberships on 2026-12-10), and proprietary enterprise features not yet built.

## Status

Active, well-resourced, and newly commercial as of 2026-12-29.
The pi repository shows about 114.7k stars and 14.6k forks as of 2026-10-13, and the release cadence tightened from roughly weekly to nearly daily through the 1.0 sprint: v0.99.0 and v0.99.1 on 2026-09-29 (codemode plus MCP landed in v0.99.0), v0.99.2 on 2026-09-30, v1.0.0 on 2026-10-01 (per the repo's releases; our [Harnesses note](../../harnesses/pi/index.md) tracks the detail), v1.0.1 on 2026-10-03, v1.0.2 on 2026-10-04, v1.0.3 plus v1.0.4 on 2026-10-05, v1.1.0 on 2026-10-07, then v1.2.0 on 2026-10-12 (per-key OpenRouter model lists and published configuration schemas), v1.3.0 on 2026-10-15 (choosing where /share uploads go, gist or radius), v1.4.0 on 2026-10-21 (image input for codemode classifiers), v1.5.0 on 2026-11-02 (extension update changelogs plus faster incremental streaming rendering), v1.5.1 on 2026-11-09, v1.5.2 on 2026-11-10, v1.6.0 on 2026-11-20 (GPT-6.2 Astra and Sol added to the OpenAI providers with Sol the new default, a breaking change to extension component render output, and find-tool path patterns made relative like grep's glob), v1.6.1 on 2026-11-25 (decision models callable from codemode's classify, one setting per transcript notice, and a dialog status kind for extension dialogs), and v1.7.0 on 2026-11-27 (terminal session resume after a restart, image generation in codemode, and GitHub Copilot prompt caching kept across thinking-level changes), then v1.8.0 on 2026-12-03 (the stateless MCP 2026-07-28 protocol revision, an mcp.json schema, unloaded llama.cpp models listed in /model, OpenRouter image models in codemode, and an appendUsage extension API), then v1.9.0 on 2026-12-09 (Google AI Ultra plan sign-in putting the plan's Gemini models on its monthly allowance, and a codemode api() lookup), v1.9.1 on 2026-12-10 (Radius memberships shipped, the system prompt naming the model it is sent to, and Radius defaulting to deepseek-v4.1-flash), and v1.10.0 on 2026-12-11 (GPT-6.3 Astra on the openai and openai-codex providers, and llama.cpp thinking levels read from the chat template), then v1.11.0 on 2026-12-21 (decision and image models declarable in models.json with classifier and image types and per-provider overrides), then v1.12.0 on 2026-12-25 (the Radius MCP install description and the Google AI Ultra sign-in error wording reworked, a moderate ReDoS in version range parsing fixed through a semver bump, and the bash tool's timeout message fixed), per the repo's releases fetched this run.
OpenClaw, the breakout assistant runtime, is built on it, which is exactly the attention he says drove acquisition offers and 3-5 calls a day before he sold to Earendil.
His blog slowed after the 2025 agent-post burst (eight agent-era posts between June and November 2025, then three in 2026 through the May 30 robot post), so the repository and release notes now carry more signal than the blog.
The Earendil arrangement is the open question: the MIT core is pledged as non-negotiable, the paid tier he promised now exists as Radius, launched out of alpha on 2026-12-10 at $15 to $195 per month (see Pricing), and the proprietary enterprise tier remains unbuilt.

## Strengths

- He argues every design refusal in the open with evidence: the Terminal-Bench 2.0 submission backing his small-prompt claim, the token accounting against MCP servers, the observability argument against black-box subagents.
- His practical artifacts (the MCP-vs-CLI benchmark, the cchistory system-prompt tracker, the agent-tools CLI collection) are directly reusable by builders on any harness.
- Two decades of open-source scar tissue, especially the RoboVM closure, gives his writing on commercialization, forks, and governance a depth almost nobody else in this space has.
- He is consistently entertaining and specific, from naming pi "entirely un-Google-able" on purpose to closing as "Pidalf", which keeps dense technical argument readable.

## Cautions

- He is an openly dictatorial maintainer: contributor issues and pull requests are auto-closed by default, and he wrote in April 2026 that he still does not trust outside contributions because everyone "is just slinging their clanker".
- The YOLO-by-default security stance is the most contested thing he ships; the Hacker News thread on his pi post became a long sandboxing argument, with commenters countering that data can be sandboxed and that anything running outside the sandbox executes with your full permissions.
- Personal-blog cadence has dropped to a few posts a year in 2026, so there is little new argument to follow beyond release notes.
- pi's independence ended in April 2026, and readers must now weigh pledged MIT-forever commitments against Earendil's paid Radius tier, a bet he himself frames through his RoboVM experience.

## Pricing

pi is MIT at its core under a pledged three-tier model: MIT core forever, Fair Source value-adds, and proprietary enterprise features not yet built as of his April 2026 sale post.
The value-add tier now exists: Earendil moved Radius out of alpha on 2026-12-10 as a paid membership extending Pi with inference, at $15 to $195 per month for a curated set of frontier and open-source language, image, and decision models inside Pi, with $1 of free usage for every $5 spent.
His essays and tools are free.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-10 | Radius membership | Introduced at $15 to $195 per month, with $1 of free usage per $5 spent. | https://earendil.com/posts/radius/ |

## Compared to

- [Armin Ronacher](../armin-ronacher/index.md): his Earendil colleague and sparring partner, and the more measured writer; Ronacher's "Armin is wrong" antagonist is the one to pick for architecture essays, Zechner for full-throated arguments with benchmarks.
- [Boris Cherny](../boris-cherny/index.md): the maximalist platform creator versus the minimalist harness creator; read them against each other to see the whole design space from 33k-token baselines down to a sub-1,000-token prompt.
- [Simon Willison](../simon-willison/index.md): Willison catalogs what exists and names what is dangerous, Zechner tells you most of what exists should not; choose Willison for landscape coverage, Zechner for design conviction.

## Bottom line

**Recommended for harness builders, capability minimalists, and anyone deciding what an agent should refuse to ship with.**
Not for teams that want turnkey guardrails, MCP-centric stacks, or a maintainer who accepts outside direction.

## Top 5 recommended reading

- [What I learned building an opinionated and minimal coding agent](https://mariozechner.at/posts/2025-11-30-pi-coding-agent/) - the pi manifesto: a sub-1,000-token system prompt, four tools, YOLO defaults, and every refusal argued with evidence including a Terminal-Bench run.
- [What if you don't need MCP at all?](https://mariozechner.at/posts/2025-11-02-what-if-you-dont-need-mcp/) - the token accounting that replaces a 13.7k-token MCP server with a 225-token CLI toolset.
- [I've sold out](https://mariozechner.at/posts/2026-04-08-ive-sold-out/) - the Earendil move explained through his libGDX and RoboVM history, with the three licensing tiers named.
- [Armin is wrong and here's why](https://mariozechner.at/posts/2025-11-22-armin-is-wrong/) - the debate with his Earendil colleague over whether LLM APIs are secretly a state synchronization problem.
- [MCP vs CLI: Benchmarking Tools for Coding Agents](https://mariozechner.at/posts/2025-08-15-mcp-vs-cli/) - the 120-run evaluation showing tool design and documentation matter more than the protocol.

## Changes

- 2026-09-24 - Created.
- 2026-09-24 - Added the Top 5 recommended reading section.
- 2026-10-03 - pi hit 1.0: v1.0.0 released 2026-10-01 after the v0.99.x sprint (repo releases fetched this run); star count refreshed to about 112k as of 2026-10-03.
- 2026-10-04 - Window audit: added the v0.99.0 codemode-plus-MCP launch (2026-09-29), which turns the MCP refusal into MCP-behind-codemode mediation, and the post-1.0 releases v1.0.1 (2026-10-03) and v1.0.2 (2026-10-04); star count re-verified at about 112k as of 2026-10-04.
- 2026-10-06 - Added the post-1.0 releases v1.0.3 and v1.0.4 (both 2026-10-05, per the repo's releases fetched this run), keeping the nearly-daily claim current; stars refreshed to about 112.8k and forks to 14.3k as of 2026-10-06.
- 2026-10-08 - Added v1.1.0 (released 2026-10-07, per the repo's releases fetched this run) as the first post-1.0 minor after the sprint; stars refreshed to about 113.4k and forks to 14.4k as of 2026-10-08.
- 2026-10-13 - Reworded a Cautions line off a banned term (YOLO-by-default security stance); meaning unchanged.
- 2026-10-13 - Added v1.2.0 (released 2026-10-12, per the repo's releases fetched this run) as the second post-1.0 minor, five days after v1.1.0; stars refreshed to about 114.7k and forks re-verified at 14.6k as of 2026-10-13.
- 2026-10-26 - Added v1.3.0 (released 2026-10-15) and v1.4.0 (released 2026-10-21) to the release record (per the repo's releases page and the GitHub releases API, both fetched this run), keeping the post-1.0 cadence current; the 2026-10-13 star and fork figures keep their as-of date.
- 2026-10-29 - The releases page still ends at v1.4.0 (2026-10-21), fetched this run; added the Pricing section the note format mandates.
- 2026-11-08 - Rotation re-verification, every cited URL re-fetched live: added v1.5.0 (released 2026-11-02, extension update changelogs and faster streaming rendering, per the repo's releases fetched this run) to the release record; the blog still ends at the 2026-05-30 robot post (homepage fetched this run).
- 2026-11-25 - Release check (repo releases refetched): added v1.5.1 (2026-11-09), v1.5.2 (2026-11-10), and v1.6.0 (2026-11-20, GPT-6.2 Astra and Sol on the OpenAI providers with Sol the default, an extension render-output breaking change, and find-tool path patterns relative like grep).
- 2026-12-02 - Rotation re-verification, every cited URL re-fetched and live: added v1.6.1 (2026-11-25, decision models in codemode, one setting per transcript notice, and a dialog status kind for extensions) and v1.7.0 (2026-11-27, terminal session resume, image generation in codemode, and GitHub Copilot prompt caching across thinking-level changes) to the release record; the blog still ends at the 2026-05-30 robot post (homepage fetched this run).
- 2026-12-04 - Rotation re-verification, every cited URL re-fetched and live: added v1.8.0 (2026-12-03, the stateless MCP 2026-07-28 protocol revision, an mcp.json schema, unloaded llama.cpp models in /model, OpenRouter image models in codemode, and an appendUsage extension API) to the release record; the blog still ends at the 2026-05-30 robot post (homepage fetched this run).
- 2026-12-13 - Rotation re-verification, every cited URL re-fetched and live: added v1.9.0 (2026-12-09, Google AI Ultra plan sign-in and a codemode api() lookup), v1.9.1 (2026-12-10, Radius memberships shipped, the system prompt naming its model, Radius defaulting to deepseek-v4.1-flash), and v1.10.0 (2026-12-11, GPT-6.3 Astra on the OpenAI providers, llama.cpp thinking levels from the chat template) to the release record; Radius moved out of alpha with memberships at $15 to $195 per month, grounding a new Pricing state and Price history (the Radius announcement fetched this run); the blog still ends at the 2026-05-30 robot post (homepage fetched this run); the GitHub profile still reads 8.2k followers.
- 2026-12-22 - Rotation re-verification, every cited URL re-fetched and live: added v1.11.0 (2026-12-21, decision and image models declarable in models.json with classifier and image types and per-provider overrides) to the release record; the blog still ends at the 2026-05-30 robot post and the Radius membership prices are unchanged (both fetched this run).
- 2026-12-29 - Rotation re-verification, every cited URL re-fetched and live: added v1.12.0 (2026-12-25, the Radius MCP install description and Google AI Ultra sign-in wording reworked, a semver ReDoS fix, and a bash tool timeout-message fix) to the release record; the blog still ends at the 2026-05-30 robot post and the Radius membership prices are unchanged (both fetched this run).

## See also

- [Pi](../../harnesses/pi/index.md) - the harness he builds, with star counts, release cadence, and the oh-my-pi fork that answers his refusals in running code
- [Armin Ronacher](../armin-ronacher/index.md) - his Earendil collaborator, second-largest pi contributor, and recurring debate opponent
- [Claude Code](../../harnesses/claude-code/index.md) - the maximalist platform he patches, benchmarks against, and cites as the reason he built pi
- [Simon Willison](../simon-willison/index.md) - the security-focused counterpoint he engages directly on prompt injection and the dual-LLM pattern

## References

- https://mariozechner.at - his homepage: post list through 2026-05-30, bio, and location
- https://mariozechner.at/posts/2025-11-30-pi-coding-agent/ - the pi design rationale: minimal prompt, four tools, refusals, Terminal-Bench run, contribution policy
- https://mariozechner.at/posts/2026-04-08-ive-sold-out/ - the Earendil move: governance, three licensing tiers, OpenClaw-driven interest, libGDX and RoboVM history
- https://mariozechner.at/posts/2025-11-02-what-if-you-dont-need-mcp/ - the anti-MCP argument with the 225-token CLI toolset versus 13.7k-token MCP server comparison
- https://github.com/badlogic - his GitHub profile as of 2026-12-29: 8.3k followers, pinned pi, pi-skills, and libgdx repositories
- https://github.com/earendil-works/pi/releases - the pi release history, grounding the v1.0.0 release of 2026-10-01 and the tightened post-1.0 cadence
- https://earendil.com/posts/radius/ - the Radius launch (2026-12-10), grounding the membership prices, the $1-in-$5 usage credit, and what Radius sells
- https://hn.algolia.com/api/v1/items/46844822 - the Hacker News thread on his pi post, dominated by the sandboxing dispute
