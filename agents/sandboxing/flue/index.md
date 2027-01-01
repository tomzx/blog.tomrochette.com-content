---
title: Flue
created: 2026-08-30
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, sandboxing, agent-frameworks, typescript, open-source]
readability: 3
audience_notes: >
  TypeScript engineers building durable agents who want sandbox choices designed into the framework.
  Assumes you know what a runtime sandbox adapter and durable execution are.
---

Flue is the Astro team's open-source TypeScript agent framework, pitched as the sandbox agent framework, where agents are React-style hook functions that run against pluggable sandboxes, from an in-memory virtual shell to remote provider VMs, with durable sessions that survive crashes and redeploys.

**Flue's contribution to this category is a taxonomy, not a boundary: a documented three-tier sandbox model (virtual, local, remote) that names the trade every agent builder was making implicitly, and it will consume a sandbox like [OpenShell](../openshell/index.md) rather than replace one.**

## What it is

An agent harness where a `'use agent'` function composes capabilities through hooks: `useModel`, `useSandbox`, `useTool`, `useSkill`, `usePersistentState`, `useSubagent`, `useMcpConnection`, so an agent's tools attach conditionally and evolve mid-conversation.
Three sandbox tiers: an in-memory virtual sandbox (emulated bash and filesystem, no process spawned, opt-in network), a `local()` host sandbox with no isolation by design and an explicit env allowlist, and remote provider sandboxes via adapters for Daytona, E2B, Modal, and Cloudflare.
Sessions are durable streams addressable over HTTP, with channels for Slack, Teams, Discord, and GitHub, OpenTelemetry observability, and deploys to Node, Cloudflare Workers, GitHub Actions, and Docker.
Built on Pi for model providers, Vite for builds, Hono for routing; Apache-2.0, Node 22.19+.
Made by the Astro Technology Company team under Fred Schott, acquired by Cloudflare in January 2026, $7M seed background.

## Status

Young and fast: 8,459 stars as of 2026-10-13, 530 forks and 82 open issues and PRs as of 2026-11-29, then 4 open issues and PRs by the repository API (1 issue only by the search API) as of 2026-12-09 and 0 by both APIs as of 2026-12-11, then 2 by the repository API as of 2026-12-16 and 3 by both APIs as of 2026-12-19, created 2026-02-07, 1,154 commits as of 2026-12-11.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=withastro/flue&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=withastro/flue&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=withastro/flue&type=date&legend=top-left" />
</picture>

Flue 2.0 (2026-07-31) is the first stable release after a ground-up hooks rewrite; the 2.2.0-next prerelease wave graduated to stable, npm `@flue/runtime` moved to 2.3.1 (2026-11-18) with the git tags caught up to v2.3.1, and the GitHub release latest alone still holds at @flue/cli@2.2.2 (2026-09-28), so two of the three release surfaces now agree.
A 3.0 beta line opened on main: v3.0.0-beta.1 tagged 2026-12-08, v3.0.0-beta.2 on 2026-12-09, v3.0.0-beta.3 on 2026-12-10, and v3.0.0-beta.4 on 2026-12-11, npm's `next` dist-tag carrying 3.0.0-beta.4 while `latest` holds at 2.3.1, and no 3.0.0 release object published as of 2026-12-16, so the GitHub releases latest still holds at @flue/cli@2.2.2.
The beta.4 cut carries a runtime fix refusing oversized records on the Cloudflare binding with base validation beside it.
The beta train carries a migration note that reply.data values are no longer arrays, runtime fixes for the unknown-provider hint under `flue run`, terminating tools' data parts in reply.data, and Gemini tool-call thought signatures on the Cloudflare binding, and development moved fully into the public repository with releases published from GitHub Actions under npm trusted publishing; beta.3 passes the Agents SDK's Pi tracing through to PiHarness on the Cloudflare binding, with CI forwarding main pushes and release tags to the Waffle factory behind a full check bar a release must pass.
Main added two commits after the beta.4 cut: the docs stating where state setters and data writers work (2026-12-17), and the Cloudflare adapter moved to agents 0.37 and Pi 1.10.0 (2026-12-18), with the three release surfaces unchanged (npm latest 2.3.1 and next 3.0.0-beta.4, the GitHub releases latest at @flue/cli@2.2.2) and the repository pushed 2026-12-18.
Main added two more commits on 2026-12-31, both blueprint fixes on the Daytona adapter (an explicit lifetime given to Daytona sandboxes, and cleanup of failed Daytona creates and pending work), with the three release surfaces unchanged (npm latest 2.3.1 and next 3.0.0-beta.4, tags at v3.0.0-beta.4, the GitHub releases latest at @flue/cli@2.2.2) and the repository pushed 2026-12-31.
**The single-author concentration is stark, about 98 percent of commits, and the API was rebuilt within six months of going public.**

## Strengths

- Production-dogfooded: it powers the triagebot that cut Astro's issue backlog from 200+ to about 20, open-sourced and documented.
- The three-tier sandbox model with sensible defaults (env allowlists, opt-in network, narrowest-environment guidance) is the clearest in the category.
- Durable execution is real: sessions survive crashes and redeploys, with per-conversation HTTP addressability.
- Credible stewardship under the Astro and Cloudflare umbrella with explicit no-lock-in goals.

## Cautions

- Single-author risk on nearly every commit.
- Hacker News commenters flagged test absence and asked what it solves that building it yourself does not.
- The 1.0 beta API was abandoned for a hooks rewrite, so expect further breaking change.
- `local()` gives agents your real host shell by design, so the framework is not an isolation boundary; security is entirely the adapter's job.

## Pricing

Free and open source under Apache-2.0, self-hosted, no paid tiers found.
Costs are your model keys and whatever remote sandbox provider you attach.

## Compared to

- [OpenShell](../openshell/index.md): the execution-environment layer with kernel enforcement; Flue sits a layer up and would consume it through an adapter.
- [agent-sandbox](../agent-sandbox/index.md): cluster-scale CRD management of sandbox pods; Flue offers no cluster-scale management but can target such infrastructure.
- Plain Docker plus hand-rolled plumbing: right when you only need a container; Flue pays off when you want durability, hooks, skills, MCP, and channels around it.

## Bottom line

**Recommended for TypeScript teams building long-lived agents who want sandbox semantics and durability as framework features rather than projects.**
Not for anyone needing the framework itself to be the security boundary, or betting on API stability in the first year after a rewrite.

## Changes

- 2026-08-30 - Created in the Sandboxing category seed, with the three-tier sandbox taxonomy and single-author risk recorded.
- 2026-09-16 - Release train moved: npm @flue/runtime to 2.0.7 (2026-09-15), GitHub releases now live with @flue/cli@2.0.7 latest, tags at v2.0.6, open issues and PRs down from 57 to 41.
- 2026-09-18 - Release train moved again: npm @flue/runtime and the GitHub releases latest both at 2.0.8 (2026-09-16), git tags still at v2.0.6, open issues and PRs down from 41 to 35.
- 2026-09-21 - Release train moved again: npm @flue/runtime and the GitHub releases latest both at 2.1.0 (2026-09-18), git tags still at v2.0.6.
- 2026-09-25 - Release train moved again: npm @flue/runtime and the GitHub releases latest both at 2.1.1 (2026-09-23), git tags still at v2.0.6.
- 2026-09-27 - Refreshed growth (8,376 stars, 41 open issues and PRs, 1,129 commits); the stable train held at 2.1.1 while a 2.2.0-next prerelease wave shipped across the packages on 2026-09-25.
- 2026-09-29 - Release train moved again: the 2.2.0-next prerelease wave graduated to stable 2.2.x, npm @flue/runtime and the GitHub releases latest both at 2.2.2 (2026-09-28), git tags still at v2.0.6; growth refreshed (8,392 stars, 47 open issues and PRs, 1,134 commits).
- 2026-10-07 - Added the withastro/flue star history chart to the Status section.
- 2026-10-13 - Recorded the npm train moving to 2.3.0 (2026-10-12) while the GitHub releases latest holds at @flue/cli@2.2.2 (2026-09-28) and git tags remain at v2.0.6, and refreshed counts (8,459 stars, 49 open issues and PRs).
- 2026-10-18 - Recorded the git tags catching up to v2.3.0, so the npm train and the tag list now agree while the GitHub releases latest still holds at @flue/cli@2.2.2 (2026-09-28).
- 2026-10-27 - Rotation re-verification: every cited URL re-fetched and alive (repository, the 2.0 rewrite post, the three-tier sandbox docs, the skeptical thread, the acquisition release, the dogfooding coverage); the three-surface release reading re-confirmed (npm and tags at 2.3.0, the GitHub releases latest still @flue/cli@2.2.2), no commit since 2026-10-17, and the fork and open-issue counts refreshed (518 forks, 52 open issues and PRs, as of 2026-10-27, the star figure untouched per the exemption).
- 2026-11-08 - Rotation re-verification: every cited URL re-fetched and alive (repository data through the GitHub API while github.com's HTML 504s from this run's fetch path, the 2.0 rewrite post, the three-tier sandbox docs, the skeptical thread, the acquisition release, the dogfooding coverage); the three-surface release reading re-confirmed (npm and tags at 2.3.0, the GitHub releases latest still @flue/cli@2.2.2), main still without a commit since 2026-10-17 with the 2026-11-07 push on branch activity, and the fork and open-issue counts refreshed (527 forks, 67 open issues and PRs, as of 2026-11-08, the star figure untouched per the exemption).
- 2026-11-14 - Rotation re-verification: every cited URL re-fetched and alive (repository data through the GitHub API, the 2.0 rewrite post, the three-tier sandbox docs, the skeptical thread at 104 points, the acquisition release, the dogfooding coverage); the three-surface release reading re-confirmed (npm and tags at 2.3.0, the GitHub releases latest still @flue/cli@2.2.2), the main-branch reading corrected (its newest commit is the v2.3.0 cut of 2026-10-12, not 2026-10-17 as the previous two bullets recorded) with the 2026-11-07 push on branch activity, and the fork and open-issue counts refreshed (528 forks, 72 open issues and PRs, as of 2026-11-14, the star figure untouched per the exemption).
- 2026-11-18 - Volatile refresh for the release train moving: npm @flue/runtime and the git tags moved to v2.3.1 (2026-11-18) while the GitHub releases latest still holds at @flue/cli@2.2.2 (2026-09-28), and the fork and open-issue counts refreshed (531 forks, 72 open issues and PRs, as of 2026-11-18, the star figure untouched per the exemption).
- 2026-11-29 - Rotation re-verification: every cited URL re-fetched (the repository through the GitHub API, the 2.0 rewrite post, the three-tier sandbox docs, the skeptical thread, the acquisition release, and the dogfooding coverage, which answers 403 to scripted fetches while the article body reads through the text-fetch path), and the three-surface release reading re-confirmed (npm and tags at 2.3.1, the GitHub releases latest still @flue/cli@2.2.2 from 2026-09-28); no commit since 2026-11-18 with the commit count holding at 1,137, and the fork and open-issue counts refreshed (530 forks, 82 open issues and PRs, as of 2026-11-29, the star figure untouched per the exemption).
- 2026-12-09 - Volatile refresh: the v3.0.0 beta line opened on main (v3.0.0-beta.1 tagged 2026-12-08 and beta.2 on 2026-12-09, npm's next dist-tag at 3.0.0-beta.2 with latest holding at 2.3.1 and the GitHub releases latest still @flue/cli@2.2.2), carrying a reply.data no-longer-arrays migration note and runtime fixes (the unknown-provider hint under flue run, terminating tools' data parts in reply.data, Gemini thought signatures on the Cloudflare binding), development moved fully into the public repository with npm trusted publishing from Actions, and open issues and PRs moved from 82 to 4 by the repository API (1 issue by the search API) as of 2026-12-09, the star figure untouched per the exemption.
- 2026-12-11 - Volatile refresh: the beta train advanced with v3.0.0-beta.3 (2026-12-10, the Agents SDK's Pi tracing passed through to PiHarness on the Cloudflare binding) tagged and on npm's next dist-tag with latest holding at 2.3.1 and the GitHub releases latest still @flue/cli@2.2.2, CI forwarding main pushes and release tags to the Waffle factory behind a pre-publish check bar, and open issues and PRs moving from 4 (1 by the search API) to 0 by both APIs as of 2026-12-11, the star figure untouched per the exemption.
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched (all alive; the dogfooding coverage answering 403 to scripted fetches while the article body reads through the text path, as recorded 2026-11-29), the beta train advanced with v3.0.0-beta.4 (2026-12-11, a runtime fix refusing oversized records on the Cloudflare binding) on npm's next dist-tag with latest holding at 2.3.1 and the GitHub releases latest still @flue/cli@2.2.2, and open issues and PRs at 2 by the repository API as of 2026-12-16, the star figure untouched per the exemption.
- 2026-12-17 - Rotation re-verification: every cited URL re-fetched (all alive; the dogfooding coverage still answering 403 to scripted fetches with the article body reading through the text path, the recorded exception holding), the three release surfaces unchanged (npm latest 2.3.1 and next 3.0.0-beta.4, the GitHub releases latest at @flue/cli@2.2.2, tags at v2.3.1) with no main push past 2026-12-11, and open issues and PRs moving from 2 to 3 by the repository API as of 2026-12-17, the star figure untouched per the exemption.
- 2026-12-19 - Volatile refresh: main's two commits since the beta.4 cut (the docs on where state setters and data writers work, the Cloudflare adapter moved to agents 0.37 and Pi 1.10.0) with the three release surfaces unchanged (npm latest 2.3.1 and next 3.0.0-beta.4, the GitHub releases latest at @flue/cli@2.2.2), open issues and PRs holding at 3 by both APIs as of 2026-12-19, with the repository pushed 2026-12-18, the star figure untouched per the exemption.
- 2026-12-23 - Volatile refresh: main's one commit since the 2026-12-19 read a docs change on 2026-12-21 (the MCP docs showing how to change MCP results and call MCP tools from code), the three release surfaces unchanged (npm latest 2.3.1 and next 3.0.0-beta.4, the GitHub releases latest at @flue/cli@2.2.2), with the repository pushed 2026-12-21.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched (all alive; the dogfooding coverage still answering 403 to scripted fetches with the article body reading through the text path, the recorded exception holding), the three release surfaces unchanged (npm latest 2.3.1 and next 3.0.0-beta.4, the GitHub releases latest at @flue/cli@2.2.2), no main commit since 2026-12-21 with open issues and PRs holding at 3 by the repository API, and the repository pushed 2026-12-21, the star figure untouched per the exemption.
- 2027-01-01 - Rotation re-verification: every cited URL re-fetched (all alive; the dogfooding coverage still answering 403 to scripted fetches with the article body reading through the text path, the recorded exception holding), the three release surfaces unchanged (npm latest 2.3.1 and next 3.0.0-beta.4, tags at v3.0.0-beta.4, the GitHub releases latest still @flue/cli@2.2.2), main's two Daytona blueprint fixes of 2026-12-31 (an explicit lifetime for Daytona sandboxes, cleanup of failed Daytona creates and pending work) the only default-branch movement, open issues and PRs moving from 3 to 4 by the repository API as of 2027-01-01, and the repository pushed 2026-12-31, the star figure untouched per the exemption.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [OpenShell](../openshell/index.md) - the isolation layer Flue would adapt to
- [Pi](../../harnesses/pi/index.md) - the provider toolkit under Flue's model layer
- [agent-sandbox](../agent-sandbox/index.md) - the cluster-scale counterpart

## References

- https://github.com/withastro/flue - repository, hook model, packages, license
- https://flueframework.com/blog/flue-2/ - the 2.0 rewrite and first stable release
- https://flueframework.com/docs/guide/sandboxes/ - the three-tier sandbox model grounding this note
- https://news.ycombinator.com/item?id=47988501 - the skeptical thread on tests and value
- https://www.cloudflare.com/press/press-releases/2026/cloudflare-acquires-astro-to-accelerate-the-future-of-high-performance-web-development/ - the acquisition behind the stewardship
- https://thenewstack.io/cloudflare-astro-triage-bot/ - the production dogfooding evidence
