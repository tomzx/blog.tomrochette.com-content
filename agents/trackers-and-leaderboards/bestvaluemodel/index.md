---
title: "bestvaluemodel"
created: 2026-10-25
updated: 2026-12-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, trackers-and-leaderboards, leaderboards, price-performance, open-source]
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

Young but demonstrating the sustained operation its first rejection demanded: created 2026-09-24, with bot-committed data refreshes landing every few hours through 2026-12-02 and the changelog showing diffs on almost every day since mid-October, including Beam 1.0's price cut and a Quasar reprice.
The feed's largest event landed on 2026-10-28 as the upstream Artificial Analysis index re-base the page itself warns about: one run removing 354 rows and re-scoring 73 (427 changes), followed by a same-day run that added Gemini 4 Carbon (High) at 59.4 as the page's new top score at a blended $8 and doubled Gemini 4 Argon's prices, and a 2026-10-29 run trimming five Claude Fable 5.1 cost-per-task figures.
The diff cadence has kept its rhythm since: a 2026-10-29 run added eight rows in one sweep (Mistral Large 4 in two settings among them) while cutting Mistral Large 4 Preview's blended price by half, a 2026-10-30 run added DeepSeek V4.1 Flash 1017 and a Qwen3.8 27B row, and a 2026-10-31 run cut that DeepSeek row's prices hours after it landed (blended $0.787 to $0.525).
November continued the pattern: a 2026-11-03 run re-scored roughly 60 rows in one sweep and pushed Gemini 4 Carbon to 60, six new rows landed on 2026-11-04 (Grok 4.6 Xhigh and GPT-5.6 Luna Max among them), Tencent Hy4 joined at 34.6 and Claude Opus 5 (Max) at 44.2 on 2026-11-05 while Gemini 4 Argon (High)'s cost per task rose from $7.68 to $9.95, Inkling 2 Small (Thinking Machines) arrived on 2026-11-06, and a 2026-11-07 run cut Nemotron 3.5 Super VL's blended price to $0.256.
The mid-November runs kept both rhythms: a 2026-11-09 sweep added nine rows headed by all five Claude Fable 5.2 settings (Max at 64.6, the page's new top score, at a blended $16), a 2026-11-12 run added the four Gemini 4 Hydrogen settings while halving the Argon and Carbon price lines (blended $8 back to $4, reversing the 2026-10-28 doubling), and a 2026-11-14 run added Gemini 4 Argon (Medium) and DeepSeek V4 Pro 0813 (High) while nudging Nemotron 3.5 Super VL back up to $0.275.
The late-November runs doubled the Gemini price lines back and kept the additions coming: a 2026-11-16 run added Qwen4 Max, a 2026-11-17 run added all ten GPT-6.2 Astra and Sol settings, a 2026-11-18 run added Inkling (High), Inkling Small (High), LFM3-1.7B, and LFM3-VL-2B while doubling Gemini 4 Carbon's prices back (blended $4 to $8, reversing the 11-12 halving), a 2026-11-19 run added the four Gemini 4 Neon settings at a blended $6, removed Gemma 4 E4B (Reasoning) two days after adding it, and trimmed Nemotron 3 Ultra's blended price, a 2026-11-20 run added Inkling 2 Mini, and a 2026-11-21 run doubled Gemini 4 Argon's prices back (blended $4 to $8).
A 2026-11-24 run removed Granite 4.2 8B (IBM) and re-scored 59 rows, 54 of them on the index, lifting Claude Fable 5.2 (Max) from 64.6 to 64.8 as the page's top score.
The entries before December sit on 2026-11-27: a 2026-11-25 run cut Muse Glimmer (High)'s blended price from $0.581 to $0.525, a 2026-11-26 run added Gemma 4 26B A4B (Reasoning) at an index of 4 and a blended $0.151 while moving 16 cost-per-task figures (Gemini 3.8 Flash (High) from $7.77 to $3.02, Step 5 Preview from $2.35 to $3.94, and Gemini 4 Argon (High) from $9.95 to $7.06), and two 2026-11-27 runs added ERNIE 5.5 Flash Preview (Baidu) at 31.3 and Quasar 1.2 358B (Max, Based on GLM-5.3) at 23.1; the 11-28 and 11-29 bot runs committed without new dated entries.
The December entries continue the cadence: a 2026-11-30 run added Step 5 (StepFun) at an index of 40.4 and a blended $1.425, a 2026-12-01 run cut Gemma 4 26B A4B (Reasoning)'s blended price from $0.151 to $0.143 and its cost per task from $0.1927 to $0.1576, and a 2026-12-02 run added Amazon Ergo at an index of 38 and a blended $1.5 while trimming Nemotron 3.5 Super VL's cost per task from $0.5453 to $0.5088.
The repository held 26 stars and 4 forks as of 2026-10-25, with no license file, no license field in package.json, and no grant in the README (checked 2026-12-02), so the code is public but carries no reuse rights.
Community footprint is zero: an HN search returns no stories as of 2026-10-25, and I found no independent write-up of any kind.
The category rejected it at one day old in September as a derivative of member Artificial Analysis; the standing decision allowed a reopen on demonstrated sustained operation, and this run resolves that reopen with admission.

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

## See also

- [Artificial Analysis](../artificial-analysis/index.md) - the measurement layer this frontier view is computed from
- [whatmodel.sh](../whatmodel-sh/index.md) - the other decision-facing composite, machine-fit instead of budget-fit
- [OpenRouter Rankings](../openrouter-rankings/index.md) - revealed spend as the counterweight to price-quality arithmetic
- [Trackers and Leaderboards Feature Matrix](../trackers-and-leaderboards-feature-matrix/index.md) - the category comparison this note joins
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - the decision layer this budget table feeds

## References

- https://bestvaluemodel.terrydjony.workers.dev/ - the live page: frontier definition, budget lookup, what-changed card, and the how-to-read caveats (fetched 200, 2026-10-25; re-fetched 200, 2026-10-28, unchanged); re-fetched 200, 2026-11-25, unchanged; re-fetched 200, 2026-11-29, the what-changed card, budget lookup, and cached-input and batch-pricing caveats present; re-fetched 200, 2026-12-02, the what-changed card and the cached-input and batch-pricing caveats present
- https://raw.githubusercontent.com/terryds/bestvaluemodel/main/README.md - architecture, the AA API attribution and its 1,000-request daily quota, and the vps.sonnylab.com inspiration (fetched 200, 2026-10-25); re-fetched 200, 2026-11-25, the free tier now reads 100 requests per 24h; re-fetched 200, 2026-11-29, quota unchanged at 100 requests per 24h; re-fetched 200, 2026-12-02, quota unchanged at 100 requests per 24h, and no license statement anywhere in the README
- https://raw.githubusercontent.com/terryds/bestvaluemodel/main/.github/workflows/update-and-deploy.yml - the every-six-hours cron and the commit-and-deploy-only-on-change design (fetched 200, 2026-10-25); re-fetched 200, 2026-11-25, cron 17 */6 * * * unchanged; re-fetched 200, 2026-11-29, cron 17 */6 * * * unchanged; re-fetched 200, 2026-12-02, cron 17 */6 * * * unchanged
- https://bestvaluemodel.terrydjony.workers.dev/data/changelog.json - the per-run diff feed, entries on nearly every day since mid-October including Beam 1.0's 2026-10-22 price cut (fetched 200, 2026-10-25; re-fetched 200, 2026-10-28, the 2026-10-28 entry holds 427 removals and 72 re-scores with no additions; re-fetched 200, 2026-10-29, the re-base reads 354 removals and 73 re-scores, a same-day follow-up adds Gemini 4 Carbon at 59.4 and doubles Argon's prices, and a 2026-10-29 entry trims five Fable costs; re-fetched 200, 2026-10-31, the 10-29 entry adds eight rows and halves Mistral Large 4 Preview, the 10-30 entry adds DeepSeek V4.1 Flash 1017 and Qwen3.8 27B, and a 10-31 entry cuts the DeepSeek row's blended price from $0.787 to $0.525; re-fetched 200, 2026-11-01, no entries after the 10-31 DeepSeek price cut; re-fetched 200, 2026-11-07, the 11-02 to 11-07 entries behind this refresh: the 11-03 run's roughly 60-row re-score with Gemini 4 Carbon at 60, the 11-04 to 11-06 additions including Tencent Hy4, Claude Opus 5 Max, and Inkling 2 Small, Argon's cost-per-task rise, and the 11-07 Nemotron 3.5 Super VL cut; re-fetched 200, 2026-11-14, the 11-09 to 11-14 entries behind this refresh: the 11-09 sweep adding nine rows including all five Claude Fable 5.2 settings (Max 64.6 at $16), the 11-10 Apodex 1.1 re-addition, the 11-12 Gemini 4 Hydrogen additions with the Argon and Carbon halvings, the 11-12 Qwen3.8-Flash-Next and Solar Pro 4 additions, and the 11-14 Argon (Medium) and DeepSeek V4 Pro 0813 (High) additions; re-fetched 200, 2026-11-21, the 11-16 to 11-21 entries behind this refresh: the Qwen4 Max addition, the ten GPT-6.2 Astra and Sol rows, the Inkling (High), Inkling Small (High), and LFM3 rows with Carbon's prices doubled back, the four Gemini 4 Neon additions with the two-day Gemma 4 E4B removal and the Nemotron 3 Ultra trim, the Inkling 2 Mini addition, and Argon's prices doubled back; re-fetched 200, 2026-11-22, no entries after the 2026-11-21 Argon doubling, the 11-22 bot run committing without a new dated entry); re-fetched 200, 2026-11-25, the 11-24 entry behind this refresh: Granite 4.2 8B removed, 59 rows re-scored with Claude Fable 5.2 (Max) at 64.8; re-fetched 200, 2026-11-29, the 11-25 to 11-27 entries behind this refresh: the Muse Glimmer (High) blended-price cut to $0.525, the Gemma 4 26B A4B (Reasoning) addition with 16 cost-per-task moves, and the ERNIE 5.5 Flash Preview and Quasar 1.2 358B additions, with no dated entry for 11-28 or 11-29; re-fetched 200, 2026-12-02, the 11-30 to 12-02 entries behind this refresh: the Step 5 addition, the Gemma 4 26B A4B (Reasoning) price cut, and the Amazon Ergo addition with the Nemotron 3.5 Super VL cost trim
- https://api.github.com/repos/terryds/bestvaluemodel - repository state: created 2026-09-24, 26 stars and 4 forks as of 2026-10-25, no license (fetched 200, 2026-10-25; re-fetched 200, 2026-10-28, pushed 2026-10-28; re-fetched 200, 2026-10-29, pushed 2026-10-29; re-fetched 200, 2026-10-31, pushed 2026-10-31; re-fetched 200, 2026-11-01, pushed 2026-11-01; star figure as the dated baseline; re-fetched 200, 2026-11-07, pushed 2026-11-07, still no license; re-fetched 200, 2026-11-14, pushed 2026-11-14, still no license; re-fetched 200 via gh api, 2026-11-21, pushed 2026-11-21, still no license; re-fetched 200 via gh api, 2026-11-22, pushed 2026-11-22, still no license; re-fetched 200 via gh api, 2026-11-25, pushed 2026-11-24, still no license; re-fetched 200 via gh api, 2026-11-29, pushed 2026-11-29, still no license; re-fetched 200 via gh api, 2026-12-02, pushed 2026-12-02, still no license (no license file, no package.json license field, no README grant, so no reuse rights) <!-- preflight-license: unknown -->
- https://api.github.com/repos/terryds/bestvaluemodel/commits?per_page=100 - 45 commits from 2026-09-24 through 2026-10-25, the sustained-operation record (fetched 200, 2026-10-25; re-fetched 200, 2026-10-28, bot data refreshes every few hours since, all "data: refresh from Artificial Analysis"); re-fetched 200 via gh api, 2026-11-25, 100 commits listed, data-refresh commits through 2026-11-24; re-fetched 200 via gh api, 2026-11-29 (per_page=12), data-refresh commits on every day from 11-23 through 11-29; re-fetched 200 via gh api, 2026-12-02 (commits since 2026-11-29), data-refresh commits on 11-29, 11-30, 12-01, and 12-02
- https://hn.algolia.com/api/v1/search?query=%22bestvaluemodel%22&tags=story - zero stories: the missing community footprint, stated as a signal (fetched 200, 2026-10-25); re-fetched 200, 2026-11-25, still zero; re-fetched 200, 2026-12-02, still zero
- https://vps.sonnylab.com/model-value-2026-07.html - the hand-maintained predecessor the project cites as inspiration, itself updated through 2026-10-24 (fetched 200, 2026-10-25); re-fetched 200, 2026-11-25; re-fetched 200, 2026-12-02
