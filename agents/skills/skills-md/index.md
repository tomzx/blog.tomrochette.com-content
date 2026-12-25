---
title: skills.md
created: 2026-10-06
updated: 2026-12-25
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, skills, registries, marketplaces, hosted-execution]
readability: 3
audience_notes: >
  Engineers deciding whether to buy hosted skill execution for their agents, and authors weighing a paid marketplace against the free registries.
  Assumes familiarity with SKILL.md packaging and MCP configuration.
---

skills.md is Hasna's hosted-execution skills marketplace: an agent finds a skill through its CLI and MCP server, the skill runs on skills.md's servers, and the finished artifacts come back to the project.

**It is this category's first paid column, and the model it sells differs from every free registry here: execution as a service, where the skill's compute happens on the vendor's machines and each run is quoted in credits before you approve it.**

## What it is

The client is a CLI and SDK (`@hasna/skills` on npm, latest 1.2.0 with 226 published versions since 2026-02-14, its source repository answering 404 as of 2026-11-25) that signs in through a browser flow and registers a stdio MCP server with the agent, documented for claude, codex, cursor, opencode, and antigravity at the 1.0 relaunch (pi and windsurf dropped from the docs, any MCP host supported by manual registration); the package asserted Apache-2.0 through 0.10.105, its last public license signal, with the 1.0+ metadata deferring to a LICENSE file no public repository carries.
The catalog is curated rather than crawled: the marketplace page listed 250 entries before it moved behind sign-in, the homepage's claim ran at 300 plus through 2026-11-29 and 290+ through 2026-12-14, and the relaunched homepage states 74 curated skills as of 2026-12-25, across generation-style tasks like blog articles, workbooks, charts, diagrams, PDFs, dashboards, and resumes, each returning downloadable artifacts.
Authors publish with `skills push`, where every push is a version; the relaunched docs carry no self-hosting page, which the site documented while the CLI, SDK, MCP server, and service code were public in the hasna/skills repository (made public 2026-09-26, answering 404 as of 2026-11-25).

## Status

**Active product through a 1.0 relaunch, near-zero community footprint.**
The npm package shipped 222 versions in roughly its first nine months (latest 0.10.105, published 2026-11-23 after 0.10.101 through 0.10.104 landed on 2026-11-22 and 11-23, on top of a fast train of execution fixes: Claude discovery and Codex v8 admissions, an ACL errno fix, the optional `@hasna/secrets` split so anonymous installs work, Codex MCP reconcile, a cached-profile lock snapshot, a Claude root-alias acceptance fix, the reviewed Cua driver native skill admitted at 0.10.96, Claude 2.1.317-319 user-scope writer measurement, then the 11-18 batch filing native drift once to its owner with bounded drift reports at 0.10.99 and admitting exact Codex 0.170.0 at 0.10.100), but the GitHub repository showed 0 stars and 0 forks as of 2026-10-13, seventeen days after it went public, and the pushes continued through my last reading from the repository itself (2026-11-18).
The train then crossed to 1.0 on 2026-12-24 (1.0.0, 1.0.1, and 1.1.0 published that day, 1.2.0 on 2026-12-25, 226 versions), the relaunch train, and 1.2.0's metadata no longer carries the dead repository's git pointer the 0.10.x metadata kept.
**On 2026-11-25 the hasna/skills repository is gone from public view.**
The GitHub API, the authenticated GitHub API, and the github.com page all answer 404, while the `hasna` organization endpoint answers with its three other public repositories and sibling API calls answered in the same window, so this reads as a deletion or a visibility change rather than an outage (renames redirect).
On 2026-11-27 the repository still answered 404 on the authenticated API, while `@hasna/skills` on npm held at 0.10.105 (published 2026-11-23) and the pricing page still read Pro at $12 per month with 1,500 credits, so nothing in the project's own pages has moved.
On 2026-11-29 the authenticated API answered 404 again, the `hasna` organization endpoint still listed its three other public repositories, the npm package held at 0.10.105 with 222 versions, and the pricing page still read Pro at $12 per month with 1,500 credits.
On 2026-12-09 the authenticated API answered 404 again with the organization endpoint still listing its three other public repositories, the npm package and pricing held, and the homepage's catalog claim moved from 300 plus to 290+ curated skills.
On 2026-12-14 the repository answered 404 again, the npm package and pricing held, the homepage's claim held at 290+, and the organization endpoint now lists two public repositories (recordings and whydot), down from the three recorded through 2026-12-09.
The marketplace page carried a privacy-policy update notice on 2026-12-14, effective 2026-12-20, with the proposed Section 3 naming the recipients of a skill run's content: OpenAI for the blog-article skill and, for routed skills, OpenRouter together with the provider named in each run's notice.
The refresh's batched GitHub pass earlier that day had still read a 2026-11-23 push, so the change landed between that pass and my fetch.
On 2026-12-19 the marketplace page serves the bare redirect notice again with no privacy banner, and the proposed-section-3 address serves the September 2026 policy with a generic section 3 (service providers only), the proposed named-recipient text gone from the static page one day before its recorded effective date.
On 2026-12-25 the product relaunched: the homepage rebuilt around the tagline "A skills library your coding agent can call" ("It finds the skill, shows you the price, and brings back finished files"), its catalog claim down from 290+ to 74 curated skills, the pricing restructured to four plans (Free $0 with 100 credits once, Pro $20, Max $49, and Ultra $99 a month, per-run credit limits 3, 25, 100, and 500, most skills free to run, US only at launch), the marketplace page's 200 redirect notice replaced by a 302 to the sign-in-gated /dashboard/skills, and the proposed-section-3 address a 301 to /privacy.
The 0.10.x npm metadata pointed at the address (`git+https://github.com/hasna/skills.git`) until the 1.0 train dropped the pointer, the package keeps publishing, the hosted service stands under the restructured pricing, and the docs no longer link self-hosting. <!-- preflight-allow: https://github.com/hasna/skills.git -->
The public marketplace page keeps signing-out visits away from the catalog: on 2026-10-09 it redirected them to the sign-in-gated /dashboard/skills page, on 2026-10-11 it returned an HTTP 200 interstitial ("This page has moved") pointing at the same sign-in-gated dashboard, and on 2026-10-16 the page states outright that the public marketplace has closed, with the catalog reachable only in the dashboard.
The site footer's GitHub link, which pointed into `hasna/apps` and returned 404 through 2026-10-11, now resolves at the `hasna/skills` repository's `apps/skills` subpath (200 as of 2026-10-16).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=hasna/skills&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=hasna/skills&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=hasna/skills&type=date&legend=top-left" />
</picture>

No Hacker News story covers the marketplace (my search returned only 4-point items about the SKILL.md filename in general), and I found no independent review, so the adoption evidence is the release cadence, not a community.
The site is candid in ways that help evaluation: its marketplace labels every hosting status unverified pending a live check, and its demo session is labeled illustrative.

## Strengths

- **Hosted execution moves the risky half off your machine: generation workloads run on the vendor's infrastructure, with only artifacts and a quoted price crossing back.**
- The credit model prices per run with an approval prompt and a per-run credit limit, so cost is a decision made before execution, not a bill after it.
- Publishing is versioned (`skills push`, `skills versions`), under a client whose public license signal ended at 0.10.105's Apache-2.0, the 1.0 train deferring to a LICENSE file whose repository answered 404 on 2026-11-25.
- It rides MCP, so any host can register it rather than only the six documented CLIs.

## Cautions

- **The community footprint is a warning in both directions: zero GitHub stars on a fifteen-day-old repo and no independent coverage mean nobody has audited the hosted execution path, which is exactly the surface that receives your prompts and briefs.**
- Skills execute server-side, so everything in a skill's prompt and your brief leaves your environment; that is the product, but it is a nonstarter for private codebases and regulated content.
The proposed Section 3 (effective 2026-12-20) named the recipients (OpenAI for the blog-article skill, OpenRouter plus the run's named provider for routed skills) but never took effect publicly, the address now a 301 to the generic /privacy policy, and the relaunch's demo carries the disclosure inline ("Your input and files for this skill are processed by a US-based AI text provider"), with paid plans US-only at launch.
- The catalog numbers moved one way across the whole life of the claim (300 plus through 2026-11-29, 290+ through 2026-12-14, then 74 on the relaunched homepage), too large a drop to be sync lag, and since 2026-10-09 only the homepage claim is publicly checkable because the marketplace page sits behind sign-in.
- Credits expire after 365 days and the CLI runs on the vendor's sign-in flow, so workflows accumulate dependency on a hosted account.

## Pricing

Freemium with metered execution, restructured at the 1.0 relaunch.
Free: $0, 100 credits once, per-run credit limit 3.
Pro: $20 per month with 2,500 credits a month, per-run limit 25.
Max: $49 per month with 6,250 credits a month, per-run limit 100.
Ultra: $99 per month with 12,500 credits a month, per-run limit 500.
Most skills are free to run (workbooks, charts, diagrams, PDFs, and resumes cost nothing); bigger jobs quote credits before you approve, a failed run costs nothing, credits expire after 365 days, per-skill credit costs can change with the quote always shown first, and paid plans require a U.S. billing address (US only at launch).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-06 | Free, Pro, credits | First recorded: Free $0, Pro $10 per month, credit packs $1-$100 with 365-day expiry | https://skills.md/ |
| 2026-10-17 | Pro | $10 -> $12 per month, now bundling 1,500 monthly credits (20% off) | https://skills.md/ |
| 2026-12-25 | Free, Pro, Max, Ultra | Observed at the 1.0 relaunch: Pro $12 -> $20 per month (1,500 -> 2,500 credits a month), Max $49 (6,250 credits) and Ultra $99 (12,500 credits) added, Free $0 now 100 credits once, per-run limits 3/25/100/500 | https://skills.md/ |

## Compared to

- skills.sh: the free telemetry-ranked registry, where skills are files you run yourself; skills.md trades the file model for hosted execution and a bill.
- SkillMD: the free verification-first index; neither grades what skills.md actually executes, and skills.md's curation is a list, not a verdict.
- Anthropic Agent Skills: the format skills.md's hosted skills imitate; there the folder runs in your harness, here it runs on Hasna's servers.

## Bottom line

**Recommended for generation-style tasks (logos, decks, brand kits) where sending a brief to a hosted runner is harmless and the credit quote keeps cost visible.**
Not for anything touching private code, secrets, or compliance boundaries, and not as a general skills registry, because the catalog is curated and small.
My disagreeable claim: this is the first skills product that could actually sustain a business, because it charges for the scarce things (compute and curation) while the free registries rank files nobody pays for, which also explains why the repo went public only once the marketplace was ready.

## Changes

- 2026-10-06 - Created in the daily refresh's skills entrant scan.
- 2026-10-07 - Added the hasna/skills star history chart to the Status section.
- 2026-10-09 - The public marketplace page moved behind the sign-in dashboard (signed-out visits now redirect to /dashboard/skills), so the 250-entry catalog count is no longer publicly checkable and only the homepage's 300-plus claim stands; the site footer's GitHub link points at hasna/apps, which returns 404, while hasna/skills stays live; the npm CLI crossed to 0.10.57 (179 versions); pricing re-verified unchanged.
- 2026-10-11 - The npm CLI crossed to 0.10.67 (189 versions); the marketplace gate re-verified, now served as a 200 redirect notice rather than an HTTP redirect but still landing signed-out visits on the sign-in-gated dashboard; the hasna/apps footer link still 404s; pricing re-verified unchanged.
- 2026-10-16 - The marketplace page now states the public marketplace has closed outright, with the catalog reachable only in the sign-in dashboard (previously a redirect notice).
- 2026-10-16 - The site footer's GitHub link, 404 in the 10-09 and 10-11 readings, now resolves at the hasna/skills apps/skills subpath; the Status 404 claim corrected.
- 2026-10-17 - Pro moved from $10 to $12 per month and now bundles 1,500 monthly credits (20% off, extra credits at pack price); the npm CLI crossed to 0.10.78 (200 versions) and the repo push moved to 2026-10-17 with stars still zero.
- 2026-10-18 - The npm CLI crossed to 0.10.81 (203 versions) and the repo push moved to 2026-10-18; pricing re-verified unchanged at the repriced levels, and the homepage now pitches the product as one API over the 300-plus catalog.
- 2026-10-20 - Routine volatile refresh: the npm CLI crossed to 0.10.83 (205 versions) and the repo push moved to 2026-10-19, stars and forks still zero; pricing re-verified unchanged at the repriced levels (Pro $12 per month with 1,500 bundled credits, Free $0 plus per-run credits), and the marketplace page again serves the sign-in redirect notice.
- 2026-10-24 - Routine volatile refresh: the repo push moved to 2026-10-23 with the npm CLI unchanged at 0.10.83 (205 versions) and stars and forks still zero; pricing re-verified unchanged at the repriced levels (Pro $12 per month with 1,500 bundled credits, Free $0 plus per-run credits).
- 2026-10-27 - Routine volatile refresh: the 2026-10-26/27 pushes are skill-execution fixes (OpenCode v2 native hook contract support, native-alias authoring guards, JSON-response draining) and the npm CLI is unchanged at 0.10.83 (205 versions) with stars and forks still zero; pricing re-verified unchanged at the repriced levels (Pro $12 per month with 1,500 bundled credits, Free $0 plus per-run credits), and the homepage still claims 300-plus curated skills.
- 2026-10-31 - Routine volatile refresh: the 2026-10-28 to 10-30 pushes are further skill-execution fixes (Codex 0.165.0 admission with capped hook context, session-lock refusals no longer blocking prompts, reviewed bundled-skill and Claude plugin options, Claude configuration-root preservation in pinned launchers, response-body timeout classification) and the npm CLI is unchanged at 0.10.83 (205 versions); pricing re-verified unchanged at the repriced levels (Pro $12 per month with 1,500 bundled credits, Free $0 plus per-run credits), and the homepage still claims 300-plus curated skills.
- 2026-11-07 - Volatile refresh: the npm CLI crossed to 0.10.94 (212 versions) on a train of execution fixes (Claude discovery and Codex v8 admissions, ACL errno fix, optional @hasna/secrets split, Codex MCP reconcile, cached-profile lock snapshot) with the repo pushed 2026-11-07 and stars and forks still at their dated zero reading; pricing re-verified unchanged at the repriced levels (Pro $12 per month with 1,500 bundled credits, Free $0 plus per-run credits), and the homepage still claims 300-plus curated skills.
- 2026-11-12 - Volatile refresh: the npm CLI crossed to 0.10.97 (215 versions), the 11-09 pushes being a Claude root-alias acceptance fix, the reviewed Cua driver native skill admitted (0.10.96), and Claude 2.1.317-319 user-scope writer measurement, with the repo pushed 2026-11-11; pricing re-verified unchanged at the repriced levels (Pro $12 per month with 1,500 bundled credits, Free $0 plus per-run credits), and the homepage still claims 300-plus curated skills.
- 2026-11-17 - Rotation re-verification: every cited URL re-fetched live and all claims held (pricing unchanged at the repriced levels, the marketplace page still serving the 200 sign-in redirect notice, npm still 0.10.97 with 215 versions, the repo still pushed 2026-11-11 with its dated zero-star reading standing, the HN search re-run with only filename-convention items); the What-it-is npm figure corrected from the stale 0.10.94/212 reading to the recorded 0.10.97/215.
- 2026-11-19 - Volatile refresh: the npm CLI crossed to 0.10.100 (217 versions) on the 11-18 batch (native drift filed once to its owner with drift reports carrying no due date and keyed one task per cause at 0.10.99, exact Codex 0.170.0 admitted with release linkage naming the requesting session at 0.10.100), with the repo pushed 2026-11-18; pricing re-verified unchanged at the repriced levels (Pro $12 per month with 1,500 bundled credits, Free $0 plus per-run credits), the homepage still claims 300-plus curated skills, and the marketplace page still serves the 200 sign-in redirect notice.
- 2026-11-25 - The hasna/skills repository answered 404 on the GitHub API, the authenticated API, and the github.com page, while the hasna organization endpoint and sibling API calls answered in the same window (a deletion or a visibility change, since renames redirect), after the refresh's batched GitHub pass that day had still read a 2026-11-23 push; the What it is self-hosting sentence and the matrix's open-source cell now carry it, the earlier zero-star reading kept as the last one; the npm train moved to 0.10.105 (222 versions, published 2026-11-23) and pricing held at the repriced levels.
- 2026-11-29 - Rotation re-verification: every cited URL re-fetched live and all claims held (the hasna/skills repository 404 again on the authenticated API with the `hasna` organization endpoint answering its three other public repositories, npm still 0.10.105 with 222 versions and its metadata still pointing at the gone repository, pricing unchanged at the repriced levels, the marketplace page still serving the 200 sign-in redirect notice, the HN search re-run with only filename-convention items); no claims moved.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched live and the repository, npm, pricing, and marketplace-gate claims all held (the hasna/skills repository 404 again on the authenticated API with the organization endpoint at its three other public repositories, npm still 0.10.105 with 222 versions, Pro still $12 per month with 1,500 credits, the marketplace page still serving the sign-in redirect notice, the HN search re-run with still no marketplace coverage); the homepage's catalog claim moved from 300 plus to 290+ curated skills (its meta description), the first downward movement recorded.
- 2026-12-14 - Rotation re-verification: every cited URL re-fetched live and the repository, npm, pricing, marketplace-gate, and HN claims all held (the hasna/skills repository 404 again on the API, npm still 0.10.105 with 222 versions and its metadata still pointing at the gone repository, Pro still $12 per month with 1,500 credits, the marketplace page still serving the sign-in redirect notice, the HN re-run with still no marketplace coverage); the organization endpoint moved from three to two public repositories (recordings and whydot), and the marketplace page began carrying a privacy-policy update notice, effective 2026-12-20, whose proposed Section 3 names the recipients of a skill run's content (OpenAI for the blog-article skill, OpenRouter plus the run's named provider for routed skills).
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched live and the repository, npm, pricing, marketplace-gate, and HN claims all held (the hasna/skills repository 404 again, the organization endpoint still at its two public repositories, npm still 0.10.105 with 222 versions, Pro still $12 per month with 1,500 credits in the homepage's full static text, the marketplace page still serving the sign-in redirect notice, the HN re-run with still no marketplace coverage); the marketplace page's privacy-policy update banner is gone and the proposed-section-3 address now serves the September 2026 policy with a generic section 3, the proposed named-recipient text no longer in the static page one day before its recorded effective date.
- 2026-12-25 - Rotation re-verification found the 1.0 relaunch: the npm train crossed to 1.0.0 (2026-12-24, with 1.0.1 and 1.1.0 the same day and 1.2.0 on 2026-12-25, 226 versions, the 1.0+ metadata dropping the dead repository's pointer and the license field moving from Apache-2.0 to SEE LICENSE IN LICENSE), the homepage rebuilt around the "A skills library your coding agent can call" tagline with the catalog claim down from 290+ to 74 curated skills, pricing restructured to Free $0 (100 credits once), Pro $20, Max $49, and Ultra $99 a month with per-run limits 3/25/100/500 and most skills free (the Price history row appended), the marketplace page's 200 redirect notice replaced by a 302 to /dashboard/skills, the proposed-section-3 address a 301 to /privacy, self-hosting gone from the docs nav, and the documented agents now claude, codex, cursor, opencode, and antigravity; every cited URL re-fetched live and the repository, npm-train, pricing, and HN claims re-read.

## See also

- [skills.sh](../skills-sh/index.md) - the free registry incumbent this monetizes against
- [SkillMD](../skillmd/index.md) - the other registry in the category, verification-first where this is execution-first
- [Anthropic Agent Skills](../anthropic-agent-skills/index.md) - the format its hosted skills follow
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the map this marketplace sits in

## References

- https://skills.md/ - the product surface: CLI and MCP flows, the plans (Free $0 with 100 credits once, Pro $20 with 2,500 credits a month, Max $49 with 6,250, Ultra $99 with 12,500, per-run limits 3/25/100/500, most skills free), 74 curated skills at the 1.0 relaunch, Hasna, Inc. (the client asserted Apache-2.0 through 0.10.105; re-fetched 2026-11-12 and 2026-11-17, pricing unchanged at the repriced levels; re-fetched 2026-11-19, 2026-11-25, and 2026-11-29, unchanged; re-fetched 2026-12-09, pricing unchanged while the catalog claim moved to 290+ curated skills in the page's meta description; re-fetched 2026-12-14, pricing and the catalog claim held; re-fetched 2026-12-19, the catalog claim held at 290+ and pricing held at the repriced levels in the full static text; re-fetched 2026-12-25, the relaunch reading: the rebuilt homepage at 74 curated skills with the four plans above, US only at launch)
- https://skills.md/marketplace - the catalog page: 250 of 250 entries with every hosting status labeled unverified when fetched 2026-10-06; since 2026-10-09 it keeps signed-out visits away from the catalog (HTTP redirect, then a 200 redirect notice on 2026-10-11, then an explicit closure notice on 2026-10-16; the 200 redirect notice still served 2026-11-17, 2026-11-19, 2026-11-25, 2026-11-29, and 2026-12-09; re-fetched 2026-12-14, the notice still served and now carrying the privacy-policy update effective 2026-12-20; re-fetched 2026-12-19, the bare redirect notice again with the privacy banner gone; re-fetched 2026-12-25, the page now a 302 to /dashboard/skills, the 200 redirect notice retired)
- https://registry.npmjs.org/@hasna/skills - the CLI package: created 2026-02-14, latest 1.2.0, 226 versions (re-fetched 2026-11-12 and 2026-11-17; re-fetched 2026-11-19, 2026-11-25, and 2026-11-29, when the package metadata still pointed at the 404 repository; re-fetched 2026-12-09, held; re-fetched 2026-12-14, still 0.10.105 with 222 versions and the pointer unchanged; re-fetched 2026-12-25, the train at 1.0.0/1.0.1/1.1.0 of 2026-12-24 and 1.2.0 of 2026-12-25, the 1.0+ metadata carrying no repository pointer and the license field moved from Apache-2.0 to SEE LICENSE IN LICENSE)
- https://api.github.com/repos/hasna/skills - the Apache-2.0 CLI, SDK, MCP, and service repo: made public 2026-09-26, pushed 2026-11-18 (GitHub API, as of 2026-11-12; re-fetched 2026-11-17 and 2026-11-19); answered 404 on 2026-11-25, 2026-11-27, 2026-11-29, 2026-12-09, 2026-12-14, and 2026-12-25 (unauthenticated and authenticated, renames redirect), so the 2026-11-18 push and the zero-star reading stay the last ones taken from it, and the 2026-12-14 check read the organization endpoint listing two public repositories (recordings and whydot), down from the three recorded through 2026-12-09, the 2026-12-25 check reading the same two <!-- preflight-allow: https://api.github.com/repos/hasna/skills -->
- https://skills.md/privacy/proposed-section-3 - the proposed Section 3 (Data sharing), effective 2026-12-20, naming the recipients of a skill run's content: OpenAI for the blog-article skill and, for routed skills, OpenRouter together with the provider named in each run's notice (fetched 2026-12-14; re-fetched 2026-12-19, the page serving the September 2026 policy with a generic section 3, the proposed named-recipient text no longer in the static page; re-fetched 2026-12-25, the address now a 301 to /privacy)
- https://hn.algolia.com/api/v1/search?query=%22skills.md%22&tags=story - the footprint scan: no marketplace coverage, the nearest hits are items about the filename convention (fetched 2026-10-06, re-run 2026-10-11, 2026-11-17, 2026-11-25, 2026-11-29, 2026-12-09, 2026-12-14, and 2026-12-25 with the same result)
