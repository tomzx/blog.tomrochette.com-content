---
title: Nathan Lambert (Interconnects)
created: 2026-08-29
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=big-pickle, llm=glm-5.3-flash, people, publications, open-models, post-training, agents, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers who want the model-and-post-training view behind agentic development: what reasoning models are, how open models compare, and where the tools actually sit.
  Assumes you use coding agents and want to understand the models and ecosystem underneath, without the marketing.
---

Interconnects, the Substack of former AI2 post-training lead Nathan Lambert, is the inside-the-labs newsletter for the models and reasoning layer under agentic development, minus the hype.

**He explains the research and the open-model ecosystem from someone who built it, which makes him the direct bridge between the frontier labs and the engineer choosing a model or an agent today.**

## What it is

A Substack newsletter, website, and interview podcast by Nathan Lambert, a machine learning researcher who was a post-training lead at the Allen Institute for AI (Ai2) and co-led the OLMo open-model effort.
The newsletter describes itself as the cutting edge of AI from inside the frontier labs, minus the hype.
His [Get Good at Agents](https://www.interconnects.ai/p/get-good-at-agents) (2026-01-21) piece and his [Claude Code](https://www.interconnects.ai/p/claude-code-hits-different) reviews document how he actually operates coding agents in his own RL research.

## Status

Active and prolific as of 2026-12-13.
The newsletter reports over 94,000 subscribers (its homepage counter reads 94,000) as of 2026-12-29, and his newest piece is "Anthropic's guardrails against open science will rapidly increase AI risk" ([2026-12-19](https://www.interconnects.ai/p/anthropics-guardrails-against-open), his open letter after Anthropic's Responsible Scaling Officer expanded the safeguards policy: knowledge in Anthropic's hands is not safer than knowledge in ours, and safety is not a problem one lab can solve alone); before it "Can you trust Hugging Face downloads as a metric of success?" ([2026-12-15](https://www.interconnects.ai/p/can-you-trust-hugging-face-downloads), paid, his open-model-economy series questioning downloads as the adoption metric while local model adoption accelerates through 2026); before it "Latest open artifacts (#26): New DeepSeek Today!, Thinking Machines on top, and finally getting Qwen 4 amid regulatory uncertainty" ([2026-12-14](https://www.interconnects.ai/p/latest-open-artifacts-26-new-deepseek), paid, with Florian Brand); before it "Advice for new people in ML" ([2026-12-11](https://www.interconnects.ai/p/advice-for-new-people-in-ml), his writeup of the talk he gave at the New in ML workshop at NeurIPS 2026, a playbook for getting noticed by building in public); before it "RSI's human factors" ([2026-12-07](https://www.interconnects.ai/p/rsis-human-factors), his case that human emotions, organizations, and contributions are under-appreciated by the AI industry); before it "Podcast #21: Amazon's Ergo Open Model, US-China Gap Check-In, Escalating Geopolitics, and 2027 RSI Predictions" ([2026-12-02](https://www.interconnects.ai/p/podcast-21-amazons-ergo-open-model), a monthly reactions podcast with Florian Brand on Amazon's Ergo and American open weights, open-license revenue share, the US open-closed model gap, frontier evals and RSI limits, and a Gemini 4 Neon review); before it "My recent talks on the state of post-training & open models" ([2026-11-30](https://www.interconnects.ai/p/my-recent-talks-on-the-state-of-post), a roundup of the recordings and slides from a flurry of recent talks for Interconnects and Trillium Labs, led by "Pushing Frontiers in Open Language Model Post-Training", his reflection on post-training becoming the core lever of frontier progress within 18 months); before it "Open-source AI without Jensen" ([2026-11-14](https://www.interconnects.ai/p/open-source-ai-without-jensen), his read of Jensen Huang's resignation as Nvidia's CEO as a major setback for the open-model ecosystem) ended a ten-day gap, and the two before that are "How big is the open model economy today?" ([2026-11-04](https://www.interconnects.ai/p/how-well-can-we-measure-open-model), paid: the first of his open-model-economy research notes, built on his freely available [Interconnects Dashboard](https://dashboard.interconnects.ai/), sizing open-model inference through the token-volume disclosures of Baseten, Fireworks, and Together AI) and "Was I wrong about open models & cyber risks?" ([2026-10-30](https://www.interconnects.ai/p/was-i-wrong-about-open-models-and), free, his self-revisit of the October 6 cyber-risk essay); they follow "Artificial Analysis v5 and the benchmarker's dilemma" ([2026-10-28](https://www.interconnects.ai/p/artificial-analysis-v5-and-the-benchmarkers), his review of the benchmarking industry: single-number indices are a trust problem, the v5 index's private benchmarks are defensible but closed to community error-finding, and its weighting widens the measured gap to open models) and the podcast "Kimi K3.1 Pro, the new cyber reality, and Muse musings" (2026-10-25); they follow the paid "Latest open artifacts (#25)" ([2026-10-20](https://www.interconnects.ai/p/latest-open-artifacts-25-deepseek), with Florian Brand: DeepSeek's V4.1 Flash 1017, the American open-weight comeback, and the first US and China moves toward controls on open models) and "Meta shakes up the frontiers, open and closed" ([2026-10-17](https://www.interconnects.ai/p/meta-shakes-up-the-frontiers-open), his US-open-weights-are-back report led by Meta's Muse Spark Open, the strongest American open model, with Reflection's Beam behind it); they follow "I expect rapid progress but not towards general superintelligence" ([2026-10-09](https://www.interconnects.ai/p/i-expect-rapid-progress-but-not-towards), his case that the visible acceleration is in engineering and infrastructure capability, that coding agents make research easier and good ideas more valuable than execution, and that pretraining research could be automated in two to three years without models changing in nature), which follows "The Cyber Risk Discourse is Broken" (2026-10-06), his argument that the open-weights cyber-risk debate is heading toward lose-lose policy, that closed-model APIs cause most documented attacks to date, and that banning open weights without also banning closed APIs would widen the offense-defense gap; it follows "The current balance of power in open models" (2026-09-21), the expanded form of testimony he prepared for Congress, and a podcast with JS Denain of Epoch AI (2026-09-22), after the RSI-skeptic essay "Why I still haven't bought into true RSI" (2026-09-19).
He released the [RLHF Book](https://rlhfbook.com/) ('26) with a companion post-training course, and his site links to open-model tools he maintains: the Artifacts Hub, an Adoption Dashboard, and the ATOM Project.
The "currently doing something new" tease after leaving Ai2 has landed: on 2026-10-01 he co-founded [Trillium Labs](https://blog.trilliumlabs.org/cp/218529442) with Tom Zick, a nonprofit for the open science of frontier AI that will build fully open post-training recipes and open infrastructure to study RSI, reward hacking, and multi-agent systems, with early support from Halcyon Futures and Schmidt Sciences.

## Strengths

- He writes about post-training, reasoning, and open models from direct authorship rather than press coverage, so the technical claims are reliable.
- He uses the coding agents under discussion in his own research work, documenting real multi-agent and RL workflows rather than demos.
- The focus on open models and candid comparisons gives readers a usable lens for model selection without relying on benchmark marketing.
- The RLHF Book and course are a rare, grounded curriculum for the post-training layer that most practitioners never get.

## Cautions

- The newsletter is opinion-driven and fast-moving, so takes can shift and need re-checking against primary sources.
- Some posts are analysis and commentary rather than new findings, and readers must separate signal from churn.
- The writing is research-oriented and assumes familiarity with fine-tuning and RL concepts.
- He is an open-model advocate, so the open-versus-proprietary framing is a side he argues from, even when balanced.

## Pricing

Free to read, reader-supported via paid subscriptions.
The RLHF Book is paid; parts of the course and companion materials are free.

## Compared to

- [Lilian Weng](../lilian-weng/index.md): both explain the model and reasoning layer, but Weng surveys the broader research canon while Lambert tracks the current open-model and post-training state.
- [Chip Huyen](../chip-huyen/index.md): the model-training microview versus the application-systems macroview; Lambert is upstream of where Huyen's survey starts.
- [Andrej Karpathy](../andrej-karpathy/index.md): both are researcher-writers who set vocabulary, but Lambert is high-cadence and tool-engaged while Karpathy is low-frequency and conceptual.

## Bottom line

**Recommended for the engineer who wants to understand the reasoning-and-post-training layer behind the agents they use, and to pick open models with good information.**
Not for anyone who wants a mostly-vendor-neutral or application-level overview; this is the model-side view, argued from an open-model vantage.

## Top 5 recommended reading

- [Get Good at Agents](https://www.interconnects.ai/p/get-good-at-agents) - His documented personal workflow for scoping and running coding agents, the piece most directly useful to engineers who use them daily.
- [Claude Code Hits Different](https://www.interconnects.ai/p/claude-code-hits-different) - His hands-on review of the leading harness from a researcher who runs coding agents inside his own RL work.
- [Reinforcement Learning from Human Feedback](https://rlhfbook.com/) - His RLHF and post-training textbook with its companion course, the durable curriculum behind everything he writes about the model layer.
- [The current balance of power in open models](https://www.interconnects.ai/p/the-current-balance-of-power-in-open) - His September 2026 state-of-the-ecosystem report, expanded from Congressional testimony and the best current read for anyone choosing between open and proprietary models.
- [Why I still haven't bought into true RSI](https://www.interconnects.ai/p/where-i-stand-on-rsi) - His most argued recent essay, showing how he reasons about frontier claims rather than repeating them.

## Changes

- 2026-08-29 - Created as the model-and-post-training band of the people and publications category expansion.
- 2026-09-16 - Subscriber count moved to over 83,000 (from over 82,000), with no new posts since the September 8 to 11 cluster.
- 2026-09-20 - New essay "Why I still haven't bought into true RSI" (2026-09-19) ended the quiet stretch after the September 8 to 11 posts.
- 2026-09-22 - Two posts after the RSI essay: "The current balance of power in open models" (2026-09-21, expanded Congressional testimony) and the Epoch AI podcast with JS Denain (2026-09-22).
- 2026-09-24 - Added the Top 5 recommended reading section.
- 2026-09-27 - Subscriber count moved to over 84,000; no new posts since the September 21 to 22 pair.
- 2026-10-04 - Window audit: added the Trillium Labs launch (2026-10-01), the nonprofit he co-founded with Tom Zick for open post-training science, resolving the "doing something new" teaser; subscriber count refreshed to over 85,000 as of 2026-10-04.
- 2026-10-07 - New essay "The Cyber Risk Discourse is Broken" (2026-10-06) now leads the newsletter, his case that the open-weights cyber-risk debate ignores trade-offs and that closed-model APIs are the documented attack vector to date; added to References (URL fetched this run).
- 2026-10-10 - New essay "I expect rapid progress but not towards general superintelligence" (2026-10-09) now leads the newsletter, his engineering-acceleration-not-RSI argument with the two-to-three-year pretraining-automation prediction; added to Status and References (URL fetched this run).
- 2026-10-25 - Two new essays added to Status and References (URLs fetched this run): "Meta shakes up the frontiers, open and closed" (2026-10-17, the US open-weight comeback led by Meta's Muse Spark Open) and the paid "Latest open artifacts (#25)" (2026-10-20, with Florian Brand, DeepSeek V4.1 Flash 1017 and early US and China open-model controls); subscriber count refreshed to over 86,000.
- 2026-10-29 - Two newer pieces added to Status and References: "Artificial Analysis v5 and the benchmarker's dilemma" (2026-10-28, the benchmarking-industry review, URL fetched this run) and the October 25 podcast (per the RSS feed fetched this run).
- 2026-11-08 - Rotation re-verification, every cited URL re-fetched live: two newer pieces added to Status and References, "Was I wrong about open models & cyber risks?" (2026-10-30, free, revisiting the cyber-risk essay) and the paid "How big is the open model economy today?" (2026-11-04, the first open-model-economy research note on the free Interconnects Dashboard, URLs fetched this run).
- 2026-11-25 - Cadence check (feed refetched): new piece "Open-source AI without Jensen" (2026-11-14), the first since November 4, making twelve between September 19 and November 14, 2026.
- 2026-12-02 - Rotation re-verification, every cited URL re-fetched and live: new piece "My recent talks on the state of post-training & open models" (2026-11-30), a roundup of the recordings and slides from his recent talks for Interconnects and Trillium Labs, making thirteen between September 19 and November 30; subscriber count refreshed to over 90,000.
- 2026-12-04 - Rotation re-verification, every cited URL re-fetched and live: new piece "Podcast #21: Amazon's Ergo Open Model, US-China Gap Check-In, Escalating Geopolitics, and 2027 RSI Predictions" (2026-12-02), a monthly reactions podcast with Florian Brand, making fourteen between September 19 and December 2; the subscriber count still reads over 90,000.
- 2026-12-13 - Rotation re-verification, every cited URL re-fetched and live: two new pieces added to Status and References, "Advice for new people in ML" (2026-12-11, his NeurIPS New in ML workshop talk writeup on building in public) and "RSI's human factors" (2026-12-07, the human factors the AI industry under-appreciates), making sixteen between September 19 and December 11; the homepage counter reads 91,000 subscribers (URLs fetched this run).
- 2026-12-22 - Rotation re-verification, every cited URL re-fetched and live: three new pieces added to Status and References, "Anthropic's guardrails against open science will rapidly increase AI risk" (2026-12-19, the open letter answering Anthropic's expanded safeguards policy), "Can you trust Hugging Face downloads as a metric of success?" (2026-12-15, paid, downloads questioned as an adoption metric), and "Latest open artifacts (#26)" (2026-12-14, paid, with Florian Brand), making nineteen between September 19 and December 19; the homepage counter reads 93,000 subscribers (URLs fetched this run).
- 2026-12-29 - Rotation re-verification, every cited URL re-fetched and live: no piece newer than the 2026-12-19 open letter (feed fetched this run); the homepage counter reads 94,000 subscribers as of 2026-12-29.

## See also

- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - the decision his model-and-reasoning coverage feeds
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the harnesses he uses and evaluates in his own research
- [Lilian Weng](../lilian-weng/index.md) - the complementary research-survey voice
- [Scaling the LLM Agent Company](../../../scaling-the-llm-agent-company/index.md) - the supervision and model questions his multi-agent RL work raises

## References

- https://www.interconnects.ai/p/anthropics-guardrails-against-open - "Anthropic's guardrails against open science will rapidly increase AI risk" (2026-12-19), the newest piece, his open letter answering Anthropic's expanded safeguards policy
- https://www.interconnects.ai/p/can-you-trust-hugging-face-downloads - "Can you trust Hugging Face downloads as a metric of success?" (2026-12-15, paid), the open-model-economy series piece on downloads as an adoption metric
- https://www.interconnects.ai/p/latest-open-artifacts-26-new-deepseek - "Latest open artifacts (#26)" (2026-12-14, paid, with Florian Brand), on the new DeepSeek, Thinking Machines atop the boards, and Qwen 4
- https://www.interconnects.ai/p/advice-for-new-people-in-ml - "Advice for new people in ML" (2026-12-11), the newest piece, his NeurIPS New in ML workshop talk writeup on building in public
- https://www.interconnects.ai/p/rsis-human-factors - "RSI's human factors" (2026-12-07), the piece before it, on the human factors the AI industry under-appreciates
- https://www.interconnects.ai/p/podcast-21-amazons-ergo-open-model - "Podcast #21: Amazon's Ergo Open Model, US-China Gap Check-In, Escalating Geopolitics, and 2027 RSI Predictions" (2026-12-02), a monthly reactions podcast with Florian Brand
- https://www.interconnects.ai/p/my-recent-talks-on-the-state-of-post - "My recent talks on the state of post-training & open models" (2026-11-30), the piece before it, a roundup of his recent talks and slides
- https://www.interconnects.ai/p/open-source-ai-without-jensen - "Open-source AI without Jensen" (2026-11-14), the piece before it
- https://natolambert.com/ - his site with background, the RLHF Book, and the open-model tools
- https://www.interconnects.ai/ - the newsletter, with subscriber and positioning claims
- https://www.interconnects.ai/feed - the RSS feed grounding the latest posts and dates
- https://www.interconnects.ai/p/get-good-at-agents - his documented agent workflow and scoping argument
- https://rlhfbook.com/ - the RLHF and post-training book and course
- https://aiweekly.co/alerts/nathan-lamberts-rlhf-course-reaches-tool-use-and-agents - a third-party note that grounds his course contents and its stated limits
- https://www.interconnects.ai/p/where-i-stand-on-rsi - the RSI-skeptic essay (2026-09-19), the post that ended his September quiet stretch
- https://www.interconnects.ai/p/the-cyber-risk-discourse-is-broken - the 2026-10-06 essay on the broken open-weights cyber-risk discourse
- https://www.interconnects.ai/p/i-expect-rapid-progress-but-not-towards - the 2026-10-09 essay on engineering acceleration without general superintelligence, grounding the newest-post claim
- https://www.interconnects.ai/p/meta-shakes-up-the-frontiers-open - the 2026-10-17 essay on the American open-weight comeback led by Meta's Muse Spark Open
- https://www.interconnects.ai/p/latest-open-artifacts-25-deepseek - the 2026-10-20 paid open-artifacts briefing with Florian Brand, on DeepSeek V4.1 Flash 1017 and early open-model regulatory moves
- https://blog.trilliumlabs.org/cp/218529442 - the Trillium Labs launch announcement (2026-10-01), grounding the nonprofit, its co-founder Tom Zick, and its open post-training mission
- https://www.interconnects.ai/p/artificial-analysis-v5-and-the-benchmarkers - the 2026-10-28 benchmarking-industry review, on index aggregation as a trust problem and the v5 index's open-versus-closed weighting
- https://www.interconnects.ai/p/was-i-wrong-about-open-models-and - the 2026-10-30 self-revisit of the cyber-risk essay
- https://www.interconnects.ai/p/how-well-can-we-measure-open-model - the 2026-11-04 paid open-model-economy research note
- https://dashboard.interconnects.ai/ - the free open-model adoption and performance dashboard his new research-note series is built on (fetched this run)
