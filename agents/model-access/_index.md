---
showArticleList: false
title: Model access
created: 2026-09-26
visible: true
status: in progress
tags: [agents, model-access]
readability: 3
---

The layer that sells access to models themselves: gateways and routers taking a percentage or, in Vercel's case, nothing on the token itself, vendor plans selling a quota (including the consumer subscriptions that carry Claude Code and Codex), flat subscriptions selling a ceiling, and the self-hosted software (LiteLLM, Bifrost, Manifest, Ollama, LocalAI, Magnitude, Plano, llamafile) that routes, serves, or distributes the same access for free.
Editors and harnesses live in their own categories; this is where the token bill gets paid.

- [Bifrost](bifrost/index.md) - Maxim's self-hosted Apache-2.0 Go gateway unifying 20-plus providers with failover, budgets, and an MCP gateway, the performance challenger to LiteLLM, 8.8k stars.
- [Cerebras Code](cerebras-code/index.md) - wafer-scale inference sold as speed, $50/$200 per month, currently sold out.
- [ChatGPT plans](chatgpt-plans/index.md) - OpenAI's subscription ladder from Go $8 to Pro tiers up to $500 per month, every tier carrying Codex.
- [Chutes](chutes/index.md) - decentralized Bittensor inference, pay-as-you-go only since it stopped selling its $10/$20 subscriptions in October 2026.
- [Claude plans](claude-plans/index.md) - Anthropic's Free/Pro/Max/Ultra subscriptions, the only non-API way to run Claude Code, from $20 to $200 per month, Ultra replacing Max 20x in November at the same price for less weekly quota and no 5-hour clock.
- [Experiential](experiential/index.md) - a YC-backed Apache-2.0 gateway at zero markup that mines agent traces to train routers and, on enterprise, a model you own.
- [GLM Coding Plan](glm-coding-plan/index.md) - Z.AI's flat monthly quota for the GLM line, from $18, restructured twice since launch.
- [Google AI plans](google-ai-plans/index.md) - the Google Plus/Pro/Ultra ladder carrying Antigravity and Gemini CLI, with credits over rate limits.
- [Kimi Code](kimi-code/index.md) - Moonshot's membership ladder for coding, $19 to $199 monthly on the Plus/Pro/Max/Ultra tiers.
- [LiteLLM](litellm/index.md) - a self-hosted MIT gateway unifying 100+ provider APIs behind one OpenAI-compatible endpoint, with routing, budgets, and spend tracking.
- [llamafile](llamafile/index.md) - Mozilla's single-file LLM distribution folding llama.cpp and Cosmopolitan Libc into one cross-platform executable, the family's distribute-instead-of-serve answer, 26.2k stars.
- [LLM Gateway](llm-gateway/index.md) - an open-source gateway charging 5% on credit top-ups with free BYOK, plus DevPass flat-rate coding plans from $29.
- [LocalAI](localai/index.md) - mudler's MIT self-hosted inference server serving a 1,255-model gallery behind OpenAI, Anthropic, Ollama, and ElevenLabs-compatible APIs with multi-user quotas, 49.5k stars.
- [Magnitude](magnitude/index.md) - a self-optimizing local inference engine (YC S25) that tunes its kernels on your device, free under Apache-2.0.
- [Manifest LLM Gateway](manifest-llm-gateway/index.md) - mnfst's MIT gateway putting API keys, consumer subscriptions, and local models behind one OpenAI-compatible endpoint with per-harness dollar caps and fallbacks, free self-hosted plus a $19/month cloud, 7.7k stars.
- [MiniMax Coding Plan](minimax-coding-plan/index.md) - token-quota subscriptions for the MiniMax line, $22 to $132 per month, born from a silent plan replacement and renamed again to the M Plan in October.
- [NanoGPT](nanogpt/index.md) - the community aggregator: hundreds of routes pay-as-you-go plus a $12 open-weight subscription.
- [Ollama](ollama/index.md) - the free local runtime and registry for open models, now paired with paid cloud tiers.
- [OpenCode Go](opencode-go/index.md) - the OpenCode team's open-model subscription ladder (Go $10, Go Plus $40, Go Teams $20 per member), usable from any agent.
- [OpenCode Zen](opencode-zen/index.md) - the OpenCode team's curated pay-per-use gateway over benchmarked endpoints, renamed OpenCode Console on the docs in late October 2026.
- [OpenRouter](openrouter/index.md) - the largest model gateway, passthrough tokens plus a 5.5% credit fee, now joining Stripe.
- [Plano](plano/index.md) - the Envoy-based self-hosted LLM gateway and agent data plane behind the Arch-Router routers, acquired by DigitalOcean in April 2026.
- [Qwen Coding Plan](qwen-coding-plan/index.md) - Alibaba Cloud's flat quota for the Qwen line plus bundled rivals, now labeled legacy in the docs while the Token Plan (Lite $6, Essential $10) sells the credits.
- [Requesty](requesty/index.md) - EU-residency gateway charging a flat 5% markup on upstream spend.
- [SuperGrok](supergrok/index.md) - xAI's subscription ladder, rebuilt in mid-October 2026 from the $30-to-$300 SuperGrok tiers into Plus $8 to Ultra $200 with X Premium and Cursor bundled and one shared weekly pool that API usage left on 2026-10-29.
- [Synthetic](synthetic/index.md) - open-weight coding-model subscriptions (Go $9, Standard $30, Big $90, Bigger $300) on weekly-regenerating credit quotas, aimed at agent users.
- [Vercel AI Gateway](vercel-ai-gateway/index.md) - Vercel's hosted gateway at provider list prices with 0% token markup, one-command setup for 29 coding agents, and no flat tier.

Its members are compared on shared rows in the [Model Access Feature Matrix](model-access-feature-matrix/index.md).

## Changes

- 2026-09-26 - Added Cerebras Code.
- 2026-09-26 - Added Chutes.
- 2026-09-26 - Added GLM Coding Plan.
- 2026-09-26 - Added Kimi Code.
- 2026-09-26 - Added MiniMax Coding Plan.
- 2026-09-26 - Added NanoGPT.
- 2026-09-26 - Added OpenCode Go.
- 2026-09-26 - Added OpenCode Zen.
- 2026-09-26 - Added OpenRouter.
- 2026-09-26 - Added Requesty.
- 2026-09-26 - Added Synthetic.
- 2026-09-26 - Added ChatGPT plans.
- 2026-09-26 - Added Claude plans.
- 2026-09-26 - Added Google AI plans.
- 2026-09-26 - Added Qwen Coding Plan.
- 2026-09-26 - Added SuperGrok.
- 2026-09-27 - Added LiteLLM.
- 2026-09-27 - Added Ollama.
- 2026-09-27 - Added Experiential.
- 2026-10-04 - Added LLM Gateway.
- 2026-10-06 - Added Magnitude.
- 2026-10-06 - Added Vercel AI Gateway.
- 2026-10-07 - Added Plano.
- 2026-10-07 - Added Bifrost.
- 2026-10-07 - Added llamafile.
- 2026-10-10 - Added LocalAI.
- 2026-12-12 - Added Manifest LLM Gateway.
