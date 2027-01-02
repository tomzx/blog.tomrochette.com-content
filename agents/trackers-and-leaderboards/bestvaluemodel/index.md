---
title: "bestvaluemodel"
created: 2026-10-25
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, trackers-and-leaderboards, leaderboards, price-performance, open-source, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers choosing a model against a budget who want the value-for-money frontier computed for them,
  and anyone deciding whether a one-person derived view deserves their trust.
  Assumes you know what price per million tokens means.
---

bestvaluemodel is a single-page, automatically refreshed view that plots every model on Artificial Analysis's Intelligence Index against its API price and computes the value frontier, the models that nothing cheaper also beats on score.

**It answers the question the member it derives from never renders directly: at my budget, which is the most capable model I can buy.**

## What it is

A static page (bestvaluemodel.terrydjony.workers.dev) plus a public repository, built by a solo developer publishing as terryds and deployed on Cloudflare Workers.
A GitHub Actions workflow fetches Artificial Analysis's free data API every six hours, commits the snapshot to the repository only when something changed, and redeploys only on change, so the git history doubles as a dated diff log of the market.
The page computes the frontier client-side (sort by price ascending, keep every model that outscores everything cheaper, ties to the higher score then the lower price) and renders it three ways: a price-versus-score scatter, a budget lookup table with a pick and a runner-up per price rung, and a full sortable table with one row per reasoning setting.
A "What changed" card renders changelog.json, a per-run diff of added, removed, re-scored, and re-priced models, capped at 90 entries.
Every number on the page belongs to one source, Artificial Analysis's Intelligence Index and prices, attributed per that API's terms, with AA's cost-per-task figures taken as published.
The operator credits a hand-maintained predecessor (vps.sonnylab.com's "Which model is worth it" chart) as the inspiration this project automates.

## Status
**Active.**
Pushed 2026-12-31, with two data-refresh commits landing that day (as of the 2027-01-01 API read).
No releases.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=terryds/bestvaluemodel&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=terryds/bestvaluemodel&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=terryds/bestvaluemodel&type=date&legend=top-left" />
</picture>

## Strengths

- The budget lookup is the only artifact in this category that turns a capability score into a purchase decision directly: find your price rung, read the pick.
- The pipeline is auditable end to end: public code, committed daily snapshots, a per-run diff feed, and a deploy that fires only when data moved.
- The reading caveats are careful for a one-person page: it documents why cached-input and batch pricing are excluded, why reasoning settings get separate rows, and that AA's cost-per-task covers fewer models.

## Cautions

- Every number is one member's measurement, so the frontier inherits Artificial Analysis's methodology wholesale; a distorted Index distorts every rung.
- One operator, 26 stars, zero independent coverage, and no license file, so there is no second pair of eyes and no reuse rights.
- The site lives on AA's free API (the README now states the free tier at 100 requests per 24 hours, attribution required, terms AA can change), so its continuity is borrowed.
- The frontier resets whenever AA re-bases the Index, and the page itself warns against comparing figures across versions.

## Pricing

Free: the page, the code, and the committed data snapshots are public, with no paid tier and no advertising.
No price history applies.

## Compared to

- [Artificial Analysis](../artificial-analysis/index.md): the first-party measurement this view consumes; AA publishes the inputs, bestvaluemodel computes the frontier AA never renders.
- [whatmodel.sh](../whatmodel-sh/index.md): the other composite that converts leaderboard data into a decision; whatmodel.sh answers what fits your machine, bestvaluemodel what fits your budget.
- [OpenRouter Rankings](../openrouter-rankings/index.md): what developers actually spend on, as the revealed-preference counterweight to what the price-quality math says they should buy.

## Bottom line

**Recommended as a quick value-for-money lookup before picking a model on a budget, and as a clean example of a derived view that shows its diffs; not as a capability source (it measures nothing itself) and not as a substitute for AA's own data.**
My disagreeable claim: this one-page derivative is more useful to a buyer than most leaderboards it sits beside, because its output is a decision rather than another number.

## Changes

- 2026-10-25 - Created, resolving the reopen the standing decision granted on demonstrated sustained operation (a month of refreshes through 2026-10-25).
- 2026-10-28 - Volatile re-verification after the 2026-10-28 push: the per-run diff feed recorded its largest event yet (427 rows removed, 72 re-scored, none added, the pattern of an upstream Artificial Analysis index re-base), with the every-few-hours bot refresh cadence unchanged.
- 2026-10-29 - Volatile re-verification after the 2026-10-29 push: the 10-28 re-base corrected to 354 removals and 73 re-scores (427 changes; the prior entry miscounted), the same-day follow-up recorded (Gemini 4 Carbon added at 59.4 as the page's new top score, Gemini 4 Argon's prices doubled), and a 2026-10-29 run trimming five Claude Fable 5.1 cost figures; the every-few-hours bot cadence continues.
- 2026-10-31 - Volatile re-verification after the 2026-10-31 push: an 2026-10-29 run added eight rows at once while halving Mistral Large 4 Preview's blended price, the 2026-10-30 run added DeepSeek V4.1 Flash 1017 and a Qwen3.8 27B row, and a 2026-10-31 run cut the DeepSeek row's prices hours after it landed (blended $0.787 to $0.525); the repository remains unlicensed and the bot cadence unchanged.
- 2026-11-07 - Volatile re-verification after the November pushes: a 2026-11-03 run re-scored roughly 60 rows in one sweep and pushed Gemini 4 Carbon to 60, the 11-04 to 11-06 runs added eight rows (Tencent Hy4 at 34.6, Claude Opus 5 Max at 44.2, Inkling 2 Small, Grok 4.6 Xhigh, and GPT-5.6 Luna Max among them) while doubling Gemini 4 Argon (High)'s cost per task from $7.68 to $9.95, and a 2026-11-07 run cut Nemotron 3.5 Super VL's blended price to $0.256; the repository remains unlicensed and the bot cadence unchanged.
- 2026-11-14 - Volatile re-verification after the mid-November pushes: a 2026-11-09 sweep added nine rows headed by all five Claude Fable 5.2 settings (Max at 64.6, the page's new top score, at a blended $16), a 2026-11-12 run added the four Gemini 4 Hydrogen settings and halved the Argon and Carbon price lines (blended $8 back to $4, reversing the 10-28 doubling), and a 2026-11-14 run added Gemini 4 Argon (Medium) and DeepSeek V4 Pro 0813 (High); the repository remains unlicensed and the bot cadence unchanged.
- 2026-11-21 - Volatile re-verification after the late-November pushes: a 2026-11-16 run added Qwen4 Max, the 2026-11-17 run added all ten GPT-6.2 Astra and Sol settings, the 2026-11-18 run added Inkling (High), Inkling Small (High), LFM3-1.7B, and LFM3-VL-2B while doubling Gemini 4 Carbon's prices back (blended $4 to $8, reversing the 11-12 halving), the 2026-11-19 run added the four Gemini 4 Neon settings at a blended $6, removed Gemma 4 E4B (Reasoning) two days after adding it, and trimmed Nemotron 3 Ultra's blended price, the 2026-11-20 run added Inkling 2 Mini, and the 2026-11-21 run doubled Gemini 4 Argon's prices back (blended $4 to $8); the repository remains unlicensed and the bot cadence unchanged.
- 2026-11-25 - Rotation re-verification with every cited URL re-fetched live, plus the 2026-11-24 push: the diff feed's 2026-11-24 entry removes Granite 4.2 8B and re-scores 59 rows (54 on the index, Claude Fable 5.2 (Max) up from 64.6 to 64.8 as the page's top score, seven cost-per-task nudges), the bot cadence holds at a commit only when data changed, and the README's free-tier quota corrected from the 1,000 requests a day this note recorded to 100 requests per 24 hours.
- 2026-11-29 - Volatile re-verification after the 2026-11-25 to 11-29 pushes: the diff feed's 2026-11-25 entry cuts Muse Glimmer (High)'s blended price from $0.581 to $0.525, the 2026-11-26 entry adds Gemma 4 26B A4B (Reasoning) at 4 while moving 16 cost-per-task figures (Gemini 3.8 Flash (High) from $7.77 to $3.02, Step 5 Preview from $2.35 to $3.94, Gemini 4 Argon (High) from $9.95 to $7.06), and two 2026-11-27 entries add ERNIE 5.5 Flash Preview (Baidu, 31.3) and Quasar 1.2 358B (Max, Based on GLM-5.3, 23.1), with the 11-28 and 11-29 bot runs committing without new dated entries; the bot cadence, the README's 100-requests-per-24h quota, and the six-hourly cron hold, and the repository remains unlicensed.
- 2026-12-02 - Volatile re-verification after the 2026-11-30 to 12-02 pushes: the diff feed's 2026-11-30 entry adds Step 5 (StepFun, 40.4), the 2026-12-01 entry cuts Gemma 4 26B A4B (Reasoning) from a blended $0.151 to $0.143, and the 2026-12-02 entry adds Amazon Ergo (38) while trimming Nemotron 3.5 Super VL's cost per task; the unlicensed reading made explicit (no license file, no package.json license field, no README grant), with the bot cadence and the README's 100-requests-per-24h quota unchanged.
- 2026-12-05 - Volatile re-verification after the 2026-12-03 and 12-04 pushes: a 2026-12-03 run re-rounded 141 rows (index figures to one decimal place, cost figures to two), and two 2026-12-04 runs added GLM-5.4 (Max) at an index of 42 and a blended $2.15, Qwen4 35B A3B (Xhigh) at 25 and $0.135, Tencent Hy4 Flash at 24 and $0.123, and MiniMax-M4 at 47 and $1.375.
- 2026-12-09 - Volatile re-verification after the 2026-12-05 to 12-08 pushes: two 2026-12-08 runs added GLM-5.4 (High) at 36 and GLM-5.4 (Low) at 31 (both at a blended $2.15), Ling 3.2 Flash (InclusionAI) at 33 ($0.111), and Muse Ember 1.1 (Max) (Meta) at 41 ($0.14), with no dated entries for 12-05 to 12-07; the bot cadence and the unlicensed reading hold.
- 2026-12-10 - Volatile re-verification after the 12-09 and 12-10 bot pushes: a 2026-12-09 entry added Solar Mini 4.5 (Upstage) at 24 and a blended $0.175, and a 2026-12-10 entry added MiniMax-M4 in four reasoning settings (Xhigh 42, Medium 41, High 40, Low 40, all at a blended $1.375), with the bot cadence and the unlicensed reading holding.
- 2026-12-12 - Volatile re-verification after the 12-11 and 12-12 bot pushes: the 2026-12-11 entry added the three remaining Qwen4 35B A3B settings (High 23, Low 23, Non-reasoning 14, all at a blended $0.135) while moving 30 cost-per-task figures upward (Claude Haiku 5.5 (Max) from $0.41 to $1.87, Grok 4.7 (Xhigh) from $7.77 to $12.43), and the 2026-12-12 entry added all six GPT-6.3 Astra settings at a blended $16 (Max 64 the highest), no top-score change; the bot cadence and the unlicensed reading hold.
- 2026-12-15 - Rotation re-verification with every cited URL re-fetched live: the site and repository unchanged (pushed 2026-12-12, still unlicensed, the 2026-12-12 changelog entry still the newest), and the vps.sonnylab.com predecessor's update-through date corrected from 2026-10-24 to 2026-12-14, the page having been rebased to Intelligence Index v5.0.1 on 6 Nov since its last read.
- 2026-12-17 - Volatile re-verification after the 2026-12-16 pushes: no data-refresh commits between 12-12 and 12-16, then the 2026-12-16 changelog entry added DeepSeek V4.1 Flash 1214 (Max) at an index of 41 and a blended $0.525 and cut Gemma 4 26B A4B (Reasoning) (blended $0.143 to $0.135, input $0.09 to $0.08, cost per task $0.16 to $0.15); the bot cadence and the unlicensed reading hold.
- 2026-12-19 - Volatile re-verification after the 2026-12-17 to 12-19 data-refresh commits: the 2026-12-17 entry added Mistral 5 Flash (Max) at 40 ($0.308) and Mistral 5 Nano (Max) at 36 ($0.15), the 2026-12-18 entry was the heaviest day this note has recorded since the 2026-10-28 re-base (six additions, 82 removals, and 85 changes: DeepSeek V4.1 Flash 1214 (High) and the five Gemini Helium settings, all at a blended $3, arrived while 82 stale rows left the table), and the 2026-12-19 entry re-added Ling 3.2 Flash at 29 ($0.111); the bot cadence and the unlicensed reading hold.
- 2026-12-22 - Volatile re-verification after the 2026-12-21 and 12-22 data-refresh commits: the 2026-12-21 entry moved Mistral 5 Nano (Max)'s cost per task from $0.56 to $0.58, and the 2026-12-22 entry added all five Claude Opus 5.6 Default-Fallback settings (Max at an index of 65, the page's new top score over Claude Fable 5.2 (Max)'s recorded 64.8, all at a blended $8), all five Claude Sonnet 5.6 settings (Max at 59, blended $4), Muse Ember 1.1 (High and Xhigh), and SubQ Savant 1.5, while Beam 1.0's prices were cut and Muse Glimmer (High)'s raised; the bot cadence and the unlicensed reading hold.
- 2026-12-25 - Volatile re-verification after the 2026-12-23 and 12-24 data-refresh commits: the 2026-12-23 entry was a single reprice (SubQ Savant 1.5's cost per task from $0.89 to $0.92) and the 2026-12-24 entry added GPT-6.3 Astra (Persistent) at an index of 61 and a blended $16 while moving 49 cost-per-task figures; the bot cadence and the unlicensed reading hold.
- 2026-12-27 - Volatile re-verification after the 2026-12-26 data-refresh commit: the feed's 2026-12-26 entry repriced in place with no additions or removals (Beam 1.0's cost per task cut from $0.50 to $0.39, ERNIE 5.5 Flash Preview's from $1.15 to $0.79, Gemini 4 Neon (Medium) up from $2.18 to $3.58 and (Xhigh) from $7.54 to $10.81, the two Gemini Helium settings and several GLM-5.3 and GLM-5.4 rows also moved), 88 entries held; the bot cadence and the unlicensed reading hold.
- 2026-12-29 - Volatile re-verification after the 2026-12-28 and 12-29 data-refresh commits: the 2026-12-28 entry added DeepSeek V4.1 Flash 1214 (Low) at an index of 35 and a blended $0.525 while trimming Beam 1.0's prices (blended $0.538 to $0.523, input $0.35 to $0.33, cost per task $0.39 to $0.38), and the 2026-12-29 entry added six rows in one sweep (DeepSeek V4.1 Flash 1214 (Non-reasoning) at 25, all four Kimi K3.2 Flash settings Xhigh 41 through Low 28, all at a blended $0.525, and Ling 3.3 Flash at 41 and $0.612), 90 entries held, at the feed's cap; the bot cadence and the unlicensed reading hold.
- 2027-01-01 - Volatile re-verification after the 2026-12-30 and 12-31 data-refresh commits: the 2026-12-30 entry moved 15 cost-per-task figures only (Gemini 4 Carbon (High) $8.75 to $8.74 and (Medium) $7.45 to $7.44 among them), the first 2026-12-31 entry cut the Grok 4.7 settings' cost per task (High $13.13 to $11.60, Low $4.38 to $4.28, Xhigh $16.07 to $14.48), and the day's second entry added all four Grok 5 settings at a blended $3 (High 60, Max 60, Medium 57, Low 48), 90 entries held, at the feed's cap; the bot cadence and the unlicensed reading hold.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Artificial Analysis](../artificial-analysis/index.md) - the measurement layer this frontier view is computed from
- [whatmodel.sh](../whatmodel-sh/index.md) - the other decision-facing composite, machine-fit instead of budget-fit
- [OpenRouter Rankings](../openrouter-rankings/index.md) - revealed spend as the counterweight to price-quality arithmetic
- [Trackers and Leaderboards Feature Matrix](../trackers-and-leaderboards-feature-matrix/index.md) - the category comparison this note joins
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - the decision layer this budget table feeds

## References

- https://bestvaluemodel.terrydjony.workers.dev/ - the live page: frontier definition, budget lookup, what-changed card, and the how-to-read caveats (re-fetched 200, 2027-01-01)
- https://raw.githubusercontent.com/terryds/bestvaluemodel/main/README.md - the AA API attribution and its 100-requests-per-24h free tier, and the vps.sonnylab.com inspiration; no license statement anywhere in the README (re-fetched 200, 2027-01-01)
- https://raw.githubusercontent.com/terryds/bestvaluemodel/main/.github/workflows/update-and-deploy.yml - the every-six-hours cron and the commit-and-deploy-only-on-change design (re-fetched 200, 2027-01-01)
- https://bestvaluemodel.terrydjony.workers.dev/data/changelog.json - the per-run diff feed behind the What-changed card, entries through 2026-12-31 (re-fetched 200, 2027-01-01)
- https://api.github.com/repos/terryds/bestvaluemodel - repository state: pushed 2026-12-31, no license field (re-fetched 200, 2027-01-01) <!-- preflight-license: unknown -->
- https://api.github.com/repos/terryds/bestvaluemodel/commits?per_page=100 - the commit history doubling as the dated diff log, data-refresh commits through 2026-12-31 (re-fetched 200, 2027-01-01)
- https://hn.algolia.com/api/v1/search?query=%22bestvaluemodel%22&tags=story - zero stories: the missing community footprint behind the Cautions line (re-fetched 200, 2027-01-01, still zero)
- https://vps.sonnylab.com/model-value-2026-07.html - the hand-maintained predecessor the project cites as inspiration, updated through 2026-12-14 (re-fetched 200, 2027-01-01)
