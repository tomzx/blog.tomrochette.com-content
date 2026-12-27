---
title: Andrej Karpathy
created: 2026-08-29
updated: 2026-12-27
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=big-pickle, llm=glm-5.3-flash, llm=glm-5.4, people, publications, developer, model-researcher]
readability: 3
audience_notes: >
  Engineers who want the conceptual vocabulary for how AI changes software, from the person who named Software 3.0, vibe coding, and the agentic-engineering line.
  Assumes you know who Andrej Karpathy is: OpenAI co-founder and former Tesla AI lead, now at Anthropic.
---

Andrej Karpathy names the eras: he coined "vibe coding", drew the line between vibe coding and agentic engineering, and reframed the current era as Software 3.0 in his 2026 essays.

**Karpathy is less a chronicler than a vocabulary-setter: his Software 3.0 framing, that the context window is now the program and verifiability defines what AI can automate, is the lens this whole section's subject matter is read through.**

## What it is

A founding member of OpenAI, former Director of AI at Tesla, and now (May 2026) a member of Anthropic's pre-training team.
He publishes conceptual essays (Software 2.0, Software 3.0, the LLM-as-OS point) and open-source teaching projects (micrograd, nanoGPT, AutoResearch), and ran the AI-education startup Eureka Labs before joining Anthropic.
His public output is the canonical reference for how software engineering itself is being reorganized around agents.

## Status

Active and central.
As of 2026-10-04 he is at Anthropic's pre-training team, refreshing his thesis in the Sequoia Ascent 2026 essay that defines Software 3.0.
His Verifiability essay (2025-11-17) lays out verifiability as the automation boundary, and his AutoResearch project demonstrates agents running research loops overnight, so his writing and his builds move together.
His Bear blog is flapping: on 2026-10-03 every karpathy.bearblog.dev URL returned 404 while karpathy.ai still called it his current blog, it served again with all posts intact on 2026-10-04, went dark again on 2026-10-05, and serves again as of 2026-10-06, so this note links the live URLs and keeps the Internet Archive snapshots in References as the durable fallback.
As of 2026-10-24 both essays and the blog index serve, and the same fetch found the 404s are client-dependent (a plain scripted client gets them, a browser user-agent does not), so the flapping reads as intermittent bot-blocking rather than the blog going away; the archive snapshots stay in References anyway.
The post list no longer ends at the Sequoia Ascent essay (2026-04-30): on 2026-10-31 he published "HackerTube", a weekend build writeup of hackertube.org, a YouTube clone serving the videos Hacker News commenters recommend, built with Opus 5.5 in about two hours, and it now leads the blog, followed by the Sequoia Ascent essay, and his GitHub activity shows nothing new from him since early September (his latest push remains nanochat on 2026-09-07, confirmed 2026-12-19).

## Strengths

- He sets the framing the rest of the field adopts: Software 3.0, agentic engineering, the context-window-as-program model.
- His theses are concrete and falsifiable, tied to the models he works on and the code he ships.
- Draws the practical line between vibe coding (prompt and pray) and disciplined agentic engineering, a distinction this section's notes presuppose.
- Pairs strong conceptual writing with working open-source implementations.

## Cautions

- He sits at the frontier labs, so his claims about agent capability reflect frontier-model economics, not the typical mid-market reality.
- Frequency is low: he publishes essays and talks rather than a daily or weekly cadence, so he is not a current-events feed.
- His vocabulary-setting role means he is widely paraphrased; verifying against his primary writing matters.

## Pricing

Free.
Essays, talks, and repositories are all public and free, with no newsletter paywall.

## Compared to

- [Steve Yegge](../steve-yegge/index.md): both name the era and build code; Karpathy from frontier research, Yegge from shipping in public.
- [Simon Willison](../simon-willison/index.md): the daily practitioner notes versus the periodic conceptual essay; read both for currency and for vocabulary.
- [Latent Space](../latent-space/index.md): Latent Space gives his Software 3.0 talk the interview treatment and spreads the framing.

## Bottom line

**Recommended for engineers who want the durable concepts behind the daily tool churn, from the person who keeps naming the eras.**
Not for people who need a current-events feed or want vendor-neutral, non-frontier framing.

## Top 5 recommended reading

- [Sequoia Ascent 2026 summary](https://karpathy.bearblog.dev/sequoia-ascent-2026/) - his Software 3.0 framing, the verifiability boundary, and the vibe coding versus agentic engineering line in one transcript (live URL fetched 2026-10-06; the Bear blog flaps, so the Internet Archive snapshot in References is the durable fallback).
- [Verifiability](https://karpathy.bearblog.dev/verifiability/) - the short essay arguing AI automates what you can verify, which explains the jagged frontier (live URL fetched 2026-10-06; the Bear blog is intermittently down).
- [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) - the pattern where an agent incrementally compiles sources into a persistent wiki instead of re-deriving answers.
- [Neural Networks: Zero To Hero](https://karpathy.ai/zero-to-hero.html) - the build-it-from-scratch course that shows what the models agents drive actually are.
- [nanoGPT](https://github.com/karpathy/nanoGPT) - the readable few-hundred-line training and model code that most hobby GPT reproduction work builds on.

## Changes

- 2026-08-29 - Created in the People and publications category, profiling the vocabulary-setter behind vibe coding, Software 3.0, and agentic engineering.
- 2026-09-02 - Corrected the verifiability essay reference to the 2025-11-17 "Verifiability" essay.
- 2026-09-24 - Added the Top 5 recommended reading section.
- 2026-10-03 - His karpathy.bearblog.dev went dark (404 on the homepage, /blog/, and both essays) while karpathy.ai still lists it as his current blog; the Sequoia Ascent and Verifiability links in Status, Top 5, and References now point to Internet Archive snapshots (2026-09-25 and 2026-08-30), both fetched this run.
- 2026-10-04 - The Bear blog returned: karpathy.bearblog.dev serves again with no posts lost, so the Sequoia Ascent and Verifiability links in Status, Top 5, and References point at the live URLs again, the restored post list re-verified (newest remains the Sequoia Ascent essay, 2026-04-30), and GitHub, karpathy.ai, and the Hacker News record showed nothing new from him in the 2026-09-24 to 2026-10-04 window.
- 2026-10-05 - The Bear blog went dark again (homepage, blog index, and both essays return 404), the second outage in three days, so the Sequoia Ascent and Verifiability links in Top 5 and References point at their Internet Archive snapshots again (both fetched this run); GitHub and the HN record show nothing new in the window.
- 2026-10-06 - The Bear blog serves again (third state change in four days: dark 2026-10-03, up 2026-10-04, dark 2026-10-05, up 2026-10-06), so the Sequoia Ascent and Verifiability links point at the live URLs again, with both Internet Archive snapshots kept in References and both fetched this run; the restored post list still ends at the Sequoia Ascent essay (2026-04-30) and GitHub still shows nothing new.
- 2026-10-24 - The Bear blog's intermittent 404s identified as client-dependent serving (browser user-agents fetch every page, plain scripted clients get 404s), the post list still ends at the Sequoia Ascent essay (2026-04-30), and his latest GitHub push remains nanochat (2026-09-07).
- 2026-11-01 - Rotation re-verification, every cited URL re-fetched: the live Medium Software 2.0 page began returning 403 to automated fetches, so its reference now points at the 2026-10-06 Internet Archive snapshot; the blog's post list moved with his new "HackerTube" essay (2026-10-31) and GitHub still ends at nanochat (2026-09-07).
- 2026-11-18 - Rotation re-verification, every cited URL re-fetched and live (the Bear blog served under a browser user-agent, its 404s still client-dependent): the post list still ends at "HackerTube" (2026-10-31), the nanochat repo's latest push remains 2026-09-07 (per the GitHub API), and no new output surfaced in the window.
- 2026-12-07 - Rotation re-verification, every cited URL re-fetched and live (the Bear blog served the scripted fetch): the post list still ends at "HackerTube" (2026-10-31), the nanochat repo's latest push remains 2026-09-07 (per the GitHub API), and the blog-index reference line corrected to name HackerTube as the newest entry, having still read the Sequoia Ascent essay.
- 2026-12-11 - Rotation re-verification, every cited URL re-fetched and live (the Bear blog served the scripted fetch again): the post list still ends at "HackerTube" (2026-10-31), the nanochat repo's latest push remains 2026-09-07 (per the GitHub API), and no new output surfaced in the window.
- 2026-12-19 - Rotation re-verification, every cited URL re-fetched and live (the Bear blog served the scripted fetch again): the post list still ends at "HackerTube" (2026-10-31), the nanochat repo's latest push remains 2026-09-07 (per the GitHub API), and no new output surfaced in the window.
- 2026-12-27 - Rotation re-verification, every cited URL re-fetched and live (the Bear blog served the scripted fetch again): the post list still ends at "HackerTube" (2026-10-31), the nanochat repo's latest push remains 2026-09-07 (per the GitHub API), and no new output surfaced in the window.

## See also

- [Context Management Patterns](../../context-management-patterns/index.md) - the context-window-as-program thesis in operational form
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the landscape his agentic-engineering line sits above
- [OpenClaw](../../assistant-runtimes/openclaw/index.md) - the assistant-family trajectory he discusses as part of the agent era
- [The Codebase Gardener](../../../the-codebase-gardener/index.md) - the human role that survives the era he names

## References

- https://karpathy.ai/ - his main site and the canonical reading list
- https://karpathy.bearblog.dev/blog/ - the Bear blog index, grounding the post list and its newest entry (HackerTube, 2026-10-31, after the Sequoia Ascent essay of 2026-04-30); it flaps (404 on 2026-10-03 and 2026-10-05, serving again as of 2026-10-06, and to a scripted fetch on 2026-12-07, 2026-12-11, and 2026-12-19)
- https://karpathy.bearblog.dev/sequoia-ascent-2026/ - the Sequoia Ascent 2026 essay defining Software 3.0, fetched live this run
- https://web.archive.org/web/20260925165449/https://karpathy.bearblog.dev/sequoia-ascent-2026/ - the durable Internet Archive snapshot of the Sequoia Ascent essay, the fallback for when the live blog is dark
- https://karpathy.bearblog.dev/verifiability/ - the Verifiability essay (2025-11-17), the automation-boundary argument, fetched live this run
- https://web.archive.org/web/20260830203738/https://karpathy.bearblog.dev/verifiability/ - the durable Internet Archive snapshot of the Verifiability essay, the fallback for when the live blog is dark
- https://karpathy.bearblog.dev/hacker-tube/ - the 2026-10-31 HackerTube post, the blog's newest entry: hackertube.org, a YouTube clone over the videos HN commenters recommend, built with Opus 5.5 in about two hours
- https://web.archive.org/web/20261006181330/https://karpathy.medium.com/software-2-0-a64152b37c35 - the original Software 2.0 essay (Internet Archive snapshot; the live Medium page returns 403 to automated fetches as of 2026-11-01)
- https://github.com/karpathy/autoresearch - the overnight agent research project
- https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f - the LLM-Wiki knowledge-base pattern
- https://techcrunch.com/2026/05/19/openai-co-founder-andrej-karpathy-joins-anthropics-pre-training-team/ - independent coverage of his move to Anthropic
