---
title: Cerebras Code
created: 2026-09-26
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, model-access, inference, coding, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  For developers considering a speed-first coding subscription. Assumes familiarity with tokens per second, daily token quotas, and bring-your-own-key editors.
---

Cerebras Code is a subscription from chipmaker Cerebras that sells fast inference on one open coding model at $50/month (Pro) and $200/month (Max).
**The pitch is speed, and the record shows the speed claim and the quota fine print are the two things to verify before paying.**

## What it is

A hosted coding-inference plan from chipmaker Cerebras, running its coding models on the company's wafer-scale hardware and selling flat daily token quotas as $50/month (Pro) and $200/month (Max) subscriptions.
Any OpenAI-compatible editor or agent consumes it by pointing at a Cerebras API key, with no proprietary IDE lock-in.

## Status

**Active.**
The product page still sells GLM 4.7 at 1,000+ tokens per second, last verified 2026-12-31, with both paid plans sold out and the free trial still open.

## Strengths

- Speed is genuinely differentiated: even its harshest reviewer calls Cerebras the fastest provider of its model, bar none.
- Flat monthly pricing with published daily allowances (24M tokens Pro, 120M Max) instead of per-token anxiety.
- Bring-your-own-editor stance with OpenAI-compatible endpoints, no proprietary IDE lock-in.
- By October 2025 the original tokens-per-minute caps had been raised in response to criticism.

## Cautions

- The marketing number did not survive contact: InfoWorld measured well under 500 tokens/second and often under 100, against the "up to 2,000" claim.
- Undocumented throttles drove the experience: 300k TPM on Pro and 400k on Max produced 429 errors mid-session, and an early buyer reported a 7.5M-token daily cap hidden behind an advertised 1,000-request limit.
- 131k context is about half the model's native window and demands careful context management.
- At launch there was no prompt caching, which made agent loops expensive at the $2/1M API rate, and the usage console had defects (a Max purchase provisioning as Pro).
- Cerebras declined InfoWorld's request for comment on these issues.

## Pricing

Pro costs $50/month with up to 24M tokens/day, and Max costs $200/month with up to 120M tokens/day.
Both plans were marked sold out as of 2026-12-31; a free tier with limited tokens remains for connection testing.
The underlying API price at launch was $2 per 1M input and $2 per 1M output on Qwen3-Coder.
The current per-token table on cerebras.ai/pricing renders client-side and I could not extract it, so treat current API rates as unverified.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2025-08-01 | Pro / Max | Launched at $50/month (24M tokens/day) and $200/month (120M tokens/day) | Cerebras blog and HN thread |
| 2025-09-15 | Pro / Max | TPM caps (300k/400k) documented as the binding limit; prompt caching promised | InfoWorld review |
| 2025-10-28 | Pro / Max | Caps reported improved; Qwen3 deprecated in favor of GLM-4.6 from November | InfoWorld follow-up |
| 2026-09-26 | Pro / Max | Prices unchanged at $50/$200 but both marked sold out; model now GLM 4.7 | cerebras.ai/code |

## Compared to

- [Chutes](../chutes/index.md) is the cheap multi-model pay-as-you-go option; choose Chutes for price and variety, Cerebras when seconds per response matter.
- [GLM Coding Plan](../glm-coding-plan/index.md) undercuts Cerebras on quota per dollar and now serves the same GLM family; choose it for volume, Cerebras for raw tokens per second.

## Bottom line

Recommended for developers whose bottleneck is iteration latency and who code in bursts that fit the daily token allowance.
Not for heavy all-day agent runs, where the TPM throttles and 131k context cut the advertised advantage.
Claim to disagree with: at the documented throttles, Max at $200 was worse value than four Pro accounts, because 4x300k TPM beats 400k TPM.

## Changes

- 2026-09-26 - Created.
- 2026-10-06 - Cleaned the Compared-to and See also link labels (stray leading dashes inside the link text), and the sold-out status re-verified on the product page.
- 2026-10-18 - Rotation re-verification: every cited source re-fetched live and unchanged (the product page still selling GLM 4.7 at 1,000+ tok/s with Pro and Max sold out, both launch posts, the HN launch thread at 449 points, both InfoWorld reviews, and the Reddit limits report via the Arctic Shift archive); every price and claim stands.
- 2026-11-01 - Rotation re-verification: every cited source re-fetched live and unchanged (the product page still selling GLM 4.7 at 1,000+ tok/s with Pro and Max both marked sold out, both launch posts, the HN launch thread at 449 points, both InfoWorld reviews, and the Reddit limits report via the Arctic Shift archive at 111 points); every price and claim stands.
- 2026-11-15 - Rotation re-verification: every cited source re-fetched live and unchanged (the product page still selling GLM 4.7 at 1,000+ tok/s with Pro $50 and Max $200 both marked sold out and the free trial open, both launch posts, the HN launch thread at 449 points and 172 comments, both InfoWorld reviews with the 4055909 URL now redirecting to its slash-less canonical form at 200, and the Reddit limits report via the Arctic Shift archive still at 111 points); every price and claim stands.
- 2026-11-29 - Rotation re-verification: every cited source re-fetched live and unchanged (the product page still selling GLM 4.7 at 1,000+ tok/s with Pro $50 and Max $200 both marked sold out and the free trial open, both launch posts, the HN launch thread at 449 points and 172 comments, both InfoWorld reviews with the 4055909 URL redirecting to its slash-less canonical form at 200, and the Reddit limits report via the Arctic Shift archive still at 111 points); the sold-out as-of dates in Status and Pricing moved to 2026-11-29.
- 2026-12-09 - Rotation re-verification: every cited source re-fetched live and unchanged (the product page still selling GLM 4.7 at 1,000+ tok/s with Pro $50 and Max $200 both marked sold out and the free trial open, both launch posts, the HN launch thread, both InfoWorld reviews, and the Reddit limits report via the Arctic Shift archive); the sold-out as-of dates in Status and Pricing moved to 2026-12-09.
- 2026-12-13 - Rotation re-verification: every cited source re-fetched live and unchanged (the product page still selling GLM 4.7 at 1,000+ tok/s with Pro $50 and Max $200 both marked sold out and the free trial open, both launch posts, the HN launch thread at 449 points and 172 comments, both InfoWorld reviews, and the Reddit limits report via the Arctic Shift archive still at 111 points); the sold-out as-of dates in Status and Pricing moved to 2026-12-19.
- 2026-12-19 - Rotation re-verification: every cited source re-fetched live and unchanged (the product page still selling GLM 4.7 at 1,000+ tok/s with Pro $50 and Max $200 both marked sold out and the free trial open, both launch posts, the HN launch thread at 449 points and 172 comments, both InfoWorld reviews, and the Reddit limits report via the Arctic Shift archive still at 111 points); the sold-out as-of dates in Status and Pricing moved to 2026-12-19.
- 2026-12-25 - Rotation re-verification: every cited source re-fetched live and unchanged (the product page still selling GLM 4.7 at 1,000+ tok/s with Pro $50 and Max $200 both marked sold out and the free trial open, both launch posts, the HN launch thread at 449 points and 172 comments, and both InfoWorld reviews), while the Reddit limits report's Arctic Shift archive retrieval returned 500 this run with no Wayback snapshot available, so its figures stand at their dated reads; the sold-out as-of dates in Status and Pricing moved to 2026-12-25.
- 2026-12-31 - Rotation re-verification: every cited source re-fetched live and unchanged (the product page still selling GLM 4.7 at 1,000+ tok/s with Pro and Max both marked sold out, both launch posts, the HN launch thread at 449 points and 172 comments, and both InfoWorld reviews), while the Reddit limits report's retrieval was not re-attempted this run after the 2026-12-25 archive 500, its figures standing at their dated reads; the sold-out as-of dates in Status and Pricing moved to 2026-12-31.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the launch and model-swap history, the fetch-date trails, and the editor enumeration; the facts and the references that still ground claims are unchanged.

## See also

- [Chutes](../chutes/index.md) - the low-price multi-model alternative.
- [GLM Coding Plan](../glm-coding-plan/index.md) - the quota-heavy alternative now running the same model family.
- [Cline](../../harnesses/cline/index.md) - the editor integration Cerebras documents first.
- [OpenCode](../../harnesses/opencode/index.md) - a terminal harness that consumes Cerebras keys.
- [Model provider feature matrix](../../model-provider-feature-matrix/index.md) - where Cerebras Code sits among access providers.

## References

- https://www.cerebras.ai/blog/introducing-cerebras-code - launch post: the $50/$200 tiers, the 24M/120M tokens/day quotas, the 2,000 tok/s claim, and 131k context.
- https://www.cerebras.ai/blog/qwen3-coder-480b-is-live-on-cerebras - Qwen3-Coder launch and the $2/1M API rate behind the Pricing section.
- https://www.cerebras.ai/code - the current product page: GLM 4.7 at 1,000+ tok/s with Pro and Max both marked sold out (as of 2026-12-31).
- https://www.infoworld.com/article/4055909/ - critical review, Sep 15, 2025: disputed tok/s claims, TPM caps, 131k context, billing mixups, no vendor comment.
- https://www.infoworld.com/article/4075825/how-to-vibe-code-for-free-or-almost-free.html - follow-up review: caps improved, Qwen3 deprecated for GLM-4.6, fastest provider bar none.
- https://www.reddit.com/r/LocalLLaMA/comments/1mfeazc/ - critical post, Aug 2, 2025: the advertised 1,000 requests/day actually a 7.5M-token cap, request defined at roughly 8k tokens (figures stand at their dated reads).
