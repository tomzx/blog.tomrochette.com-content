---
title: Plano
created: 2026-10-07
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, model-access, llm-gateway, self-hosted]
readability: 3
audience_notes: >
  Engineers choosing self-hosted gateway software to sit in front of their model providers.
  Assumes you know OpenAI-compatible APIs, BYOK, and what an Envoy proxy does.
---

Plano is Katanemo Labs' open-source, Envoy-based proxy for AI agents: an LLM gateway that routes model traffic by preference, with agent orchestration, guardrails, and observability in the same data plane.

**It enters this category as self-hosted gateway software, the slot LiteLLM holds, but its center of gravity has already widened from LLM gateway to agent data plane under new ownership, and that widening is the fact to watch.**

## What it is

A Rust data plane built on Envoy by a founding team that previously built Envoy at Lyft, the AWS API Gateway, and safety infrastructure at Meta, configured from one YAML file that declares agents, model providers with your own API keys, and filter chains.
It speaks OpenAI-compatible chat completions on both sides: apps and agents point at Plano's local LLM gateway (the default setup exposes one OpenAI-compatible gateway endpoint), and Plano routes to the provider you configured, with fallbacks, rate limiting, and traffic shaping from the Envoy layer.
The routing intelligence is the team's own small models: a 4B-parameter Plano-Orchestrator picks the agent, and the Arch-Router lineage (a 1.5B preference-aligned router) picks the model.
The project launched as Arch, then archgw (three Hacker News launches between 2024-10 and 2025-07), and carried the Plano name by its January 2026 relaunch.
Katanemo Labs was acquired by DigitalOcean on April 2, 2026, with co-founder and CEO Salman Paracha joining as SVP of AI.

## Status

Active and well resourced: 7,087 stars and 489 forks as of 2026-10-14, Apache-2.0, with releases resuming on 2026-10-24 after nearly a month's pause (0.4.38 bumped Envoy to v1.37.8 for a Brotli CVE fix and improved agent text extraction, 0.4.39 followed the same day), 0.4.39 the latest release and the repo pushed 2026-10-24 (as of 2026-10-25).
0.4.40 then shipped 2026-11-30 (user prompt logs moved to debug in the zdr component), and the 11-30 and 12-01 default-branch pushes hardened the internal LLM egress listener to require a provider hint and reworked the CI (hurl 8 JSONPath, a seeded Plano cache, secret jobs skipped on forks), with 0.4.40 the latest release and the repo pushed 2026-12-01 (as of 2026-12-10).
The 2026-12-13 default-branch push then made the brightstaff model-listener output filter fail closed when it errors or denies (#1071), with 0.4.40 still the latest release and the repo pushed 2026-12-13 (as of 2026-12-13).
The 2026-12-28 rotation re-read every cited source with nothing moved: 0.4.40 still the latest release and the repo pushed 2026-12-13, the product site's banner still at v0.4.40 Signals above the unchanged DigitalOcean acquisition banner and footer, the announcement post rendering its body text (Vinay Kumar), and the launch threads holding at 118, 66, and 8 points (as of 2026-12-28).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=katanemo/plano&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=katanemo/plano&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=katanemo/plano&type=date&legend=top-left" />
</picture>

The launch record is unusually deep for this category: the archgw Show HN of 2025-07-12 drew 118 points, the Arch-Router announcement drew 66 points a week earlier, and the Plano relaunch drew 8 in January 2026.
DigitalOcean's acquisition press release names Plano as the open-source piece of its Agentic Inference Cloud strategy, and the hosted Plano models are served free from the US-central region as a first-run experience.

## Strengths

- Model routing is preference-based rather than benchmark-based: you describe what you want in natural language and the Arch-Router lineage picks the provider, which no other member here does.
- It runs on stock Envoy (WASM filters, cluster-level rate limiting and failover), so the traffic layer is battle-tested rather than bespoke.
- Guardrail, jailbreak, and moderation hooks sit in the same proxy, enforced on every request outside application code.
- Free and open source under Apache-2.0 with no token fees: your provider keys bill you directly.
- The small routing models keep the decision layer cheap, single-digit milliseconds per the launch thread.

## Cautions

- The objection from its own 118-point thread stands: dozens of AI gateways do this, a commenter called Kong far ahead on features and adoption, and Plano's answer (Envoy pedigree, agent-native protocols) is a bet, not a measurement.
- The product has pivoted from LLM gateway to "AI-native proxy and data plane for agentic apps" under DigitalOcean, so model access is now one feature among orchestration, signals, and guardrails, and the roadmap belongs to a cloud vendor.
- Preference-based routing can misroute, the fallback is your own configuration, and I found no independent benchmark of Arch-Router or Plano-Orchestrator routing accuracy.
- The hosted free models are a first-run convenience only: production use means self-hosting or contacting the team for API keys, so there is no published hosted path.

## Pricing

Pricing does not apply: the data plane is free and open source under Apache-2.0 with no token markup, your providers bill you directly, and the hosted Plano models are free for a first-run experience with production access by contact, as of 2026-10-07.

## Compared to

[LiteLLM](../litellm/index.md) is the same self-hosted, zero-fee gateway idea with a far larger community and a weekly release cadence; choose LiteLLM for provider breadth and budgets, Plano when agent routing and guardrails belong in the same proxy.
[Experiential](../experiential/index.md) also routes at zero markup but is hosted-first and mines your traffic; Plano keeps everything on your infrastructure.
[Ollama](../ollama/index.md) serves models locally where Plano only routes to them, so a local stack can pair the two.

## Bottom line

Recommended for teams already standing up Envoy-style infrastructure that want agent routing, guardrails, and LLM fallbacks in one self-hosted layer.
Not for anyone who wants a mature, focused model gateway today, where LiteLLM is the safer pick.
My disagreeable claim: as a model-access product Plano is a side quest inside an agent-platform bet, and DigitalOcean's ownership makes it more likely to narrow around their cloud than to chase the gateway incumbents.

## Changes

- 2026-10-07 - Created when this run's awesome-list scan surfaced the renamed katanemo/plano gateway.
- 2026-10-21 - Full re-verification: every cited URL re-fetched and every claim held; the acquisition citation moved from the Business Wire press release, which now blocks fetches, to DigitalOcean's own announcement post.
- 2026-10-25 - Release train refresh: 0.4.38 and 0.4.39 published 2026-10-24, the first releases since 2026-09-28 (an Envoy v1.37.8 bump for CVE-2026-111497 plus agent-text extraction fixes), with the repo pushed 2026-10-24; stars stand at their 2026-10-14 verification.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart's light-scheme source (it carried the dark-theme parameter; only the dark source may).
- 2026-11-03 - Rotation re-verification: every cited URL re-fetched live (repository API, README, the product site, the DigitalOcean announcement, both Hacker News URLs, and the releases feed) with every claim held, 0.4.39 still the latest release and the repo pushed 2026-10-24 unchanged; the DigitalOcean post rendered navigation-only in this fetch, so the acquisition claim stands on the product site's own acquisition banner and footer from the same run.
- 2026-11-12 - Rotation re-verification: every cited URL re-fetched live (repository API, README, the product site, the DigitalOcean announcement, both Hacker News queries, and the releases feed) with every claim held, 0.4.39 still the latest release and the repo pushed 2026-10-24 unchanged; the DigitalOcean post again rendered navigation-only, so the acquisition claim again stands on the product site's own banner and footer; nothing moved.
- 2026-11-26 - Rotation re-verification: every cited URL re-fetched live (the repository API, the README, the product site, the DigitalOcean announcement, both Hacker News URLs, and the releases feed) with every claim held, 0.4.39 still the latest release and the repo pushed 2026-10-24 unchanged; the DigitalOcean post rendered its body text this time (Vinay Kumar, updated April 2, 2026), so the acquisition claim now stands on that page as well as the product site's own banner; nothing moved.
- 2026-12-02 - Release refresh: 0.4.40 shipped 2026-11-30 (user prompt logs moved to debug in zdr), and the 11-30 and 12-01 default-branch pushes hardened the internal LLM egress listener to require a provider hint and reworked the CI (hurl 8 JSONPath, a seeded Plano cache, secret jobs skipped on forks), with 0.4.40 the latest release; the repo pushed 2026-12-01; stars stand at their 2026-10-14 verification.
- 2026-12-10 - Rotation re-verification: every cited URL re-fetched live (repository API, README, the product site, the DigitalOcean announcement, both Hacker News queries, the 118-point Show HN item, and the releases feed) with every claim held, 0.4.40 still the latest release and the repo pushed 2026-12-01 unchanged; the product site's banner now at v0.4.40 Signals beside the unchanged acquisition banner and footer; the DigitalOcean post again rendering navigation-only, so the acquisition claim again stands on the product site's own banner and footer.
- 2026-12-13 - Push refresh: the default branch made the brightstaff model-listener output filter fail closed on error or denial (#1071), with 0.4.40 still the latest release; the repo pushed 2026-12-13; stars stand at their 2026-10-14 verification.
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched live (repository API, README, the product site, the DigitalOcean announcement, both Hacker News URLs, and the releases feed) with every claim held, 0.4.40 still the latest release and the repo pushed 2026-12-13 unchanged; the DigitalOcean post rendered its body text this time (Vinay Kumar, April 2, 2026), so the acquisition claim now stands on that page as well as the product site's banner and footer; the README no longer states the default gateway port, so the note drops the port-12001 detail; stars stand at their 2026-10-14 verification.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched live (repository API, README, the product site, the DigitalOcean announcement, both Hacker News queries, and the releases feed) with every claim held, 0.4.40 still the latest release and the repo pushed 2026-12-13 unchanged; the product site's banner still at v0.4.40 Signals beside the unchanged acquisition banner and footer; the DigitalOcean post rendering its body text (Vinay Kumar), so the acquisition claim stands on that page as well as the product site's banner and footer; stars stand at their 2026-10-14 verification.

## See also

- [LiteLLM](../litellm/index.md) - the self-hosted gateway incumbent this one challenges.
- [Experiential](../experiential/index.md) - the other zero-markup router, hosted-first.
- [LLM Gateway](../llm-gateway/index.md) - the hosted low-fee gateway counterpart.
- [Ollama](../ollama/index.md) - the local serving layer Plano can route to.

## References

- https://api.github.com/repos/katanemo/plano - 7,081 stars, 487 forks, Rust, Apache-2.0, pushed 2026-09-28, created 2024-07-09 as archgw (fetched via the GitHub API, 2026-10-07; re-fetched 2026-10-14 at 7,087 stars, 489 forks; re-fetched 2026-10-21, pushed 2026-10-07 unchanged, 0.4.37 still latest; re-fetched 2026-10-25, pushed 2026-10-24; re-fetched 2026-11-03, pushed 2026-10-24 unchanged; re-fetched 2026-11-12, pushed 2026-10-24 unchanged; re-fetched 2026-12-10, pushed 2026-12-01 unchanged; re-fetched 2026-12-20, pushed 2026-12-13 unchanged, 0.4.40 still latest, Apache-2.0); re-fetched 2026-12-26, pushed 2026-12-13 unchanged, 0.4.40 still latest, Apache-2.0).; re-fetched 2026-12-28, pushed 2026-12-13 unchanged, 0.4.40 still latest, Apache-2.0
- https://raw.githubusercontent.com/katanemo/plano/main/README.md - YAML configuration model, OpenAI-compatible gateway on port 12001, 4B orchestrator, free hosted first-run models, Envoy base (fetched 200, 2026-10-07; re-fetched 2026-10-21 with those claims unchanged; re-fetched 2026-11-03 with those claims unchanged; re-fetched 2026-11-12 with those claims unchanged; re-fetched 2026-12-10 with those claims unchanged; re-fetched 2026-12-20 with the YAML model, the OpenAI-compatible gateway, and the 4B-parameter orchestrator claims standing but the port-12001 wording gone from the README, its example YAML now showing an app on port 8001, so the note drops the port detail); re-fetched 2026-12-26 with the YAML model, the OpenAI-compatible gateway, and the 4B-parameter orchestrator claims standing and no port-12001 wording.; re-fetched 2026-12-28 with the YAML model, the OpenAI-compatible gateway, and the 4B-parameter orchestrator claims standing and no port-12001 wording
- https://planoai.dev - positioning as AI-native proxy and data plane, the v0.4.37 banner, and the DigitalOcean acquisition banner and footer (fetched 200, 2026-10-07; re-fetched 2026-10-21 with the banners unchanged; re-fetched 2026-11-03 with the banner now at v0.4.39 and the acquisition banner and footer unchanged; re-fetched 2026-11-12 with the v0.4.39 Signals banner and the acquisition banner and footer unchanged; re-fetched 2026-12-10 with the banner now at v0.4.40 Signals and the acquisition banner and footer unchanged; re-fetched 2026-12-20 with the banner still at v0.4.40 Signals and the DigitalOcean acquisition banner and footer unchanged); re-fetched 2026-12-26 with the banner still at v0.4.40 Signals and the DigitalOcean acquisition banner and footer unchanged).; re-fetched 2026-12-28 with the banner still at v0.4.40 Signals and the DigitalOcean acquisition banner and footer unchanged
- https://www.digitalocean.com/blog/digitalocean-acquires-katanemo-labs-inc - DigitalOcean's own announcement of the April 2, 2026 Katanemo Labs acquisition (fetched 200, 2026-10-21; it replaces the Business Wire release cited at creation, which now returns 403 to fetches; re-fetched 2026-11-03 resolving 200 but rendering navigation-only, so the claim rests this run on the product site's own banner and footer; re-fetched 2026-11-12 again rendering navigation-only, the same grounding standing; re-fetched 2026-12-10 again rendering navigation-only, the same grounding standing; re-fetched 2026-12-20 rendering its body text this time (Vinay Kumar, DigitalOcean Chief Product Officer, April 2, 2026), so the acquisition claim now stands on that page as well as the product site's banner and footer); re-fetched 2026-12-26 rendering its body text (Vinay Kumar, DigitalOcean Chief Product & Technology Officer), the same grounding standing).; re-fetched 2026-12-28 rendering its body text (Vinay Kumar), the same grounding standing
- https://hn.algolia.com/api/v1/items/44546265 - the 118-point archgw Show HN: the Envoy-pedigree founding team, the WASM filter architecture, and the Kong crowding objection with the founders' reply (fetched 200, 2026-10-07; re-fetched 2026-10-21 unchanged; re-fetched 2026-11-03 unchanged; re-fetched 2026-11-12 unchanged at 118 points; re-fetched 2026-12-10 unchanged at 118 points; re-fetched 2026-12-20 unchanged at 118 points); re-fetched 2026-12-26 unchanged at 118 points).; re-fetched 2026-12-28 unchanged at 118 points
- https://hn.algolia.com/api/v1/search?query=katanemo&hitsPerPage=10 - the 66-point Arch-Router thread (2025-07-01) and the 8-point Plano relaunch (2026-01-06) (fetched 200, 2026-10-07; re-fetched 2026-10-21 unchanged; re-fetched 2026-11-03 with the query still matching and all three cited threads in place; re-fetched 2026-11-12 with all three cited threads in place at 118/66/8 points; re-fetched 2026-12-10 with the same threads in place at 118/66/8 points; re-fetched 2026-12-20 with the same threads in place at 118/66/8 points); re-fetched 2026-12-26 with the same threads in place at 118/66/8 points).; re-fetched 2026-12-28 with the same threads in place at 118/66/8 points
- https://api.github.com/repos/katanemo/plano/releases?per_page=5 - 0.4.37 published 2026-09-28 (fetched 200, 2026-10-07; re-fetched 2026-10-21, still latest; re-fetched 2026-10-25 reading 0.4.38 and 0.4.39, both of 2026-10-24, with the Envoy CVE bump and agent-text extraction fixes in their notes; re-fetched 2026-11-03, 0.4.39 still latest; re-fetched 2026-11-12, 0.4.39 still latest; re-fetched 2026-12-02 reading 0.4.40 of 2026-11-30 the latest release; re-fetched 2026-12-10 with 0.4.40 still the latest release; re-fetched 2026-12-20 with 0.4.40 still the latest release); re-fetched 2026-12-26 with 0.4.40 still the latest release).; re-fetched 2026-12-28 with 0.4.40 still the latest release
