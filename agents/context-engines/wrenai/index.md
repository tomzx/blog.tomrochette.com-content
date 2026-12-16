---
title: WrenAI
created: 2026-10-10
updated: 2026-12-16
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, context-engines, semantic-layer, text-to-sql, genbi]
readability: 3
audience_notes: >
  Engineers wiring analytics agents to governed data warehouses who need business definitions to survive the trip into the prompt.
  Assumes you know what a semantic layer and MCP are; this is a context engine over business data, not code.
---

WrenAI is Canner's open-source GenBI engine: a governed semantic layer (MDL as reviewable YAML in your repo) plus an AI context layer that gives agents you already run the business meaning behind your data, so their questions come back as correct, guarded SQL and shareable dashboards.

**The context-engine reading is the point: schemas tell an agent where data lives, Wren tells it what the data means (approved metrics, enums, units, joins, worked examples), and that context is versioned in git rather than baked into one vendor's chat UI, which makes it this category's first engine over business semantics instead of code.**

## What it is

An Apache-2.0 core (MDL semantic layer, governed text-to-SQL, MCP server, CLI, SDK, and an installable agent skill that fetches workflow guides on demand) with commercial Wren AI Cloud and self-hosted Enterprise editions on top, made by Canner; the repository's LICENSE is a path-based overview (Apache-2.0 on the code paths and root files, CC BY 4.0 on `docs/`, the AGPL-3.0 text carried ahead of any future module, per-package manifests governing published artifacts) that GitHub's detection reports as NOASSERTION.
The pipeline claims schema-aware retrieval, MDL planning, dry-plan validation, row limits, value profiling, and structured errors with hints, and serves 22+ data sources (BigQuery, Snowflake, PostgreSQL, ClickHouse, Databricks, and more) on one Apache DataFusion engine.
Delivery is built for agents: `pip install wrenai` for the CLI and SDK, an MCP server, and a roughly 50-line discovery stub via `npx skills add Canner/WrenAI` so instructions match the installed version.
Everything Wren writes is plain YAML and Markdown in a repo you own, and Git Sync turns that repo into a governed team deployment with CI on definition changes.

## Status

Established and active: 17,877 stars as of 2026-10-18, 2,150 forks and 233 open issues and pull requests as of 2026-12-16, created 2024-03-13, with main ten commits above wren-v0.18.1 (published 2026-12-08, its notes dated 2026-12-07) and eighteen above the wren-core-py-v0.8.3 tag of 2026-11-30 and nineteen above wren-semantic-core-v0.5.2 of 2026-11-25, every one but the ten newest shipped inside those releases (compare checked 2026-12-16); the 2026-11-17 primary-key TO_MANY core fix (#2860) and the 2026-11-23 model-qualified identity fix (#2863) first shipped inside the component release wren-semantic-core-v0.5.2, the identity fix again inside wren-core-py 0.8.3 (published 2026-11-30, its notes dated 2026-11-25); wren-v0.18.0 was published 2026-11-10 and wren-v0.17.1 on 2026-10-30, with PyPI (wrenai) tracking 0.18.1 across 22 releases and wren-core-py 0.8.3 across 18 (re-checked 2026-12-08).
Release 0.18.0 serves a project-bound agent and governed MCP through a shared context layer (the follow-up commit addressing the deferred review findings landed the same week), alongside fixes that keep result columns sharing a name in JSON output, preserve physical-column renames across Ossie export/import, respect CTE visibility when expanding semantic models, and scope flag grouping to its select.

Release 0.18.1 (published 2026-12-08, notes dated 2026-12-07) is a fix release shipping the 2026-11-23 to 12-07 main work recorded above as unreleased: aggregates multiplied by CTEs and derived tables flagged (#2864), ClickHouse scalar subquery scope kept in aggregate aliases (#2893), toNullable kept off LAG and LEAD values ClickHouse cannot make nullable (#2871), unresolved columns rejected in MDL-only scopes (#2851), MinIO requests signed for a configurable region (#2877), DuckDB files named like a built-in catalog attached (#2876), ClickHouse ARRAY JOIN aliases accepted in MDL column validation (#2886), SecretStr values fingerprinted in `to_key_string` (#2895), lockfile patches for high and moderate advisories (#2857), and the core docs index link fixes (#2866); main sat even with the tag when checked 2026-12-08 (ten commits above it since, the unreleased 2026-12-10 through 12-16 rounds in Changes, the newest the 2026-12-16 genbi round: snapshot parquet files registered before the mdl loads (#2910) and `wren genbi open` supporting HTTP byte-range requests and `--host` (#2919), beside the LangChain-example and OSS-introduction docs commits).
Release 0.17.0 shipped the Apache Ossie work recorded here on 10-24 (the `wren context import` and `export` ossie commands joining dbt and OpenMetadata, plus importing a Wren project from an OpenMetadata catalog) alongside ClickHouse dialect-translation fixes, JSON output that keeps dates and integers intact, an MCP SDK major-version pin, and wren-core-py 0.8.2 (2026-10-23) with the DISTINCT ON column fix in the bindings, with the wren-v0.17.1 patch (2026-10-30) carrying the DuckDB 2.0 `to_arrow_table` compatibility fix between it and 0.18.0.
The docs page claims SOC 2 Type II certification and quotes 17.8k GitHub stars (re-fetched 2026-12-15); its old 17-plus data-source figure is gone (the README stays at 22-plus), closing the discrepancy flagged on 2026-10-11.
The community footprint is lopsided: a Hacker News title search finds three WrenAI threads, the largest at 6 points (re-checked 2026-12-08), so nearly five figures of stars have produced no front-page discussion; the unrestricted keyword search's thousand-plus matches are mostly substring false positives such as renaissance.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Canner/WrenAI&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Canner/WrenAI&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Canner/WrenAI&type=date&legend=top-left" />
</picture>

## Strengths

- Business context that survives review: metric definitions and examples live as diffable YAML in pull requests, which is the governance story most text-to-SQL tools skip.
- It meets agents where they are: MCP, CLI, and a skill for Claude Code, Cursor, Cline, and Codex, with no new chat product to adopt.
- The guardrails are named and mechanical (dry-plan validation, row limits, structured errors), which is what governed SQL actually requires.
- Open core with a workable self-host path; since the 2026-11-15 removal of the free cloud tier, the cloud entry is a card-required trial and the free option is the self-hosted core.

## Cautions

- Every accuracy claim is vendor-run: the README's comparison table and correctness story are marketing artifacts, and no independent benchmark of the governed-SQL quality exists in the fetched material.
- The credit model prices questions, not seats: cloud tiers meter usage in credits, so a rollout that succeeds gets more expensive, and row- and column-level control, audit, and the evaluation framework sit behind the $559 monthly tier (MCP moved into Essential in the same November 2026 restructure that removed the free tier).
- The category fit is a scope call: it is an engine over business semantics and produces SQL plus dashboards, not code context, so it sits at the edge of what this section covers.
- Deep BI-market competition (traditional BI tools and bare semantic layers) is the vendor's own framing, and the accuracy table that frames it is unchanged marketing.

## Pricing

Free open-source core (Apache-2.0 on the code paths and CC BY 4.0 on the docs, per the repository's path-based LICENSE; self-hostable, no UI).
Essential Cloud is $179 per month billed annually (13,200 annual credits, extra credits at $0.10, rollover up to 2x) and now includes the MCP server and embedded API; Enterprise Cloud is $559 per month billed annually (24,000 annual credits) adding row- and column-level data control, the evaluation framework, and thread tracing, with LDAP/AD and OIDC as a paid add-on that Enterprise Plus includes; Enterprise Plus is quoted by sales: self-hosted in your own cloud, on-prem, or air-gapped, licensed by concurrent sessions rather than credits, annual contract only, adding SSO and SCIM 2.0.
Both cloud plans carry a card-required free trial, now 14 days (lengthened from the 7 days recorded through 2026-11-21, per the pricing page and billing docs fetched 2026-11-24) and 20 free monthly credits on top of the included pool, expiring at each month's end; the standalone free cloud tier the site listed through October (20 credits a month, 2 projects, 2 members, 10 tables per project) is gone from the pricing page and the billing docs as of 2026-11-15, the docs' users-and-projects line now reading unlimited, and the open-core page's FAQ still sends evaluators to that free Cloud tier as stale copy.
All figures as of 2026-12-08.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-10 | Free | Recorded at $0, 20 monthly credits, 2 projects, 2 members | https://www.getwren.ai/pricing |
| 2026-10-10 | Essential Cloud | Recorded at $179/month billed annually, 13,200 annual credits | https://www.getwren.ai/pricing |
| 2026-10-10 | Enterprise Cloud | Recorded at $559/month billed annually, 24,000 annual credits | https://www.getwren.ai/pricing |
| 2026-11-15 | Free cloud tier | Removed from the public pricing page and the billing docs: the 20 monthly credits became an add-on to both paid Cloud plans, the 7-day trial now requires a credit card, the 2-project/2-member/10-table caps are gone (users and projects unlimited), and the MCP server moved from Enterprise into Essential. | [getwren.ai/pricing](https://www.getwren.ai/pricing) |
| 2026-11-24 | Essential Cloud, Enterprise Cloud | Free trial lengthened from 7 to 14 days, still card-required; plan prices, credits, and the Enterprise Plus terms unchanged. | [getwren.ai/pricing](https://www.getwren.ai/pricing) |

## Compared to

- [Context7](../context7/index.md): the other outside-knowledge context engine, injecting library docs; Context7 serves code knowledge, WrenAI serves your business's data semantics.
- [qmd](../qmd/index.md): local hybrid search over your own docs and notes; qmd is generic retrieval, WrenAI is structured, governed semantics for warehouses.
- [Sourcegraph code context platform](../sourcegraph-code-context/index.md): the code-context platform with the only published scale threshold; both sell context to any agent over MCP, one over code and one over data.

## Bottom line

**Recommended for teams whose analytics agents already write SQL but keep missing what metrics mean: the git-versioned semantic layer over MCP is a working context engine for data work.**
Not for code tasks, and not for anyone who needs independently verified SQL accuracy, since every quality claim here is the vendor's own.

## Changes

- 2026-10-10 - Created from the hybrid-execution and context-engines resolution pass, placed in this category as the first data-semantic context engine (business meaning rather than code).
- 2026-10-11 - Re-checked the flagged docs-versus-README data-source discrepancy (docs 17+, README 22+, both unchanged) and refreshed the volatile numbers (17,841 stars); the credit tiers re-verified unchanged against the live pricing page.
- 2026-10-11 - Added Vanna to See also, the archived text-to-SQL RAG ancestor admitted to the category the same day.
- 2026-10-12 - Added the Enterprise Plus tier (self-hosted, concurrent-session licensed, quoted by sales) to the pricing section; the three credit tiers re-verified unchanged against the live pricing page, and the volatile numbers refreshed (17,848 stars).
- 2026-10-22 - Rotation re-verification: every cited URL re-fetched, the star-history picture block corrected (its light-theme source and fallback carried the dark theme), and the docs-versus-README data-source discrepancy closed (the docs page now quotes 17.8k GitHub stars and no longer carries a source count); pricing tiers re-verified unchanged, forks and open issues refreshed.
- 2026-10-24 - Recorded the context import/export surface gaining Apache Ossie (2026-10-22, joining dbt and OpenMetadata under one import command with a matching export) and wren-core-py 0.8.2 (2026-10-23, the DISTINCT ON fix shipped in the bindings); volatile numbers refreshed (2,067 forks, 257 open issues, pushed 2026-10-23).
- 2026-10-27 - Recorded wren-v0.17.0 (published 2026-10-27: the Ossie context import/export commands and rename, OpenMetadata catalog project import, ClickHouse dialect-translation fixes, JSON output keeping dates and integers intact, and an MCP SDK major-version pin) with PyPI wrenai tracking 0.17.0; volatile numbers refreshed (2,070 forks, 262 open issues, pushed 2026-10-27).
- 2026-10-30 - Recorded wren-v0.17.1 (2026-10-30: the DuckDB 2.0 `to_arrow_table` compatibility fix) with PyPI tracking 0.17.1; volatile numbers refreshed (2,073 forks, 263 open issues, pushed 2026-10-30) and the credit tiers re-verified unchanged against the live pricing page.
- 2026-11-06 - Recorded main's unreleased SDK fixes (2026-11-02: cold connector initialization synchronized, and agent prompts now include v5 business rules); no release since wren-v0.17.1.
- 2026-11-11 - Recorded wren-v0.18.0 (2026-11-10: a project-bound agent and governed MCP served through a shared context layer, with the deferred-review follow-up, result columns sharing a name kept in JSON output, physical-column renames preserved across Ossie export/import, CTE visibility respected in semantic-model expansion, and flag grouping scoped to its select) with PyPI tracking 0.18.0; volatile numbers refreshed (2,091 forks, 246 open issues, pushed 2026-11-10).
- 2026-11-15 - Full rotation re-verification: every cited URL re-fetched and intact (repository and README still at 22-plus data sources, the releases feed, pull request #2821, PyPI at 0.18.0, the pricing page, the docs portal quoting 17.8k stars and SOC 2 Type II, and the HN search with the largest thread at 6 points); volatile numbers refreshed (2,106 forks, 249 open issues, pushed 2026-11-13); recorded main's unreleased SDK fix (2026-11-13: each project's .env secrets resolved per toolkit); no release since wren-v0.18.0.
- 2026-11-15 - Recorded the tier restructure observed on the pricing page and billing docs: the standalone free cloud tier (20 credits a month, 2 projects, 2 members, 10 tables per project) no longer exists, 20 free monthly credits became an add-on to both paid Cloud plans, the 7-day trial requires a credit card, the MCP server moved from Enterprise into Essential, and users and projects now read unlimited; the Pricing section rewritten, the stale Enterprise-gates-MCP caution corrected, and a Price history row appended.
- 2026-11-21 - Full rotation re-verification: every cited URL re-fetched and intact (the repository and README still at 22-plus data sources, the releases feed still topped by wren-v0.18.0, pull request #2821, PyPI at 0.18.0, the pricing page with Essential $179, Enterprise $559, and Enterprise Plus quoted by sales, the docs portal quoting 17.8k stars and SOC 2 Type II, the billing docs with the card-required trial and the 20-credit add-on, and the HN search with the largest thread at 6 points); recorded main's 2026-11-19 commits (the core docs index rebuild and the stale wren-README link fixes) as docs-only and non-material per the standing ruling, with the repository's 2026-11-20 pushed date read as off-main activity; volatile numbers refreshed (2,119 forks, 247 open issues); no release since wren-v0.18.0.
- 2026-11-24 - Recorded main's unreleased 2026-11-23 batch (the engine rejecting unresolved unqualified columns in MDL-only scopes during offline SQL planning, #2851, and model-qualified column identity preserved across relationship projections, #2863, with the SDK docs for per-project .env resolution, #2865); PyPI re-checked unchanged at 0.18.0; forks and open issues refreshed (2,124 and 248); no release since wren-v0.18.0.
- 2026-11-24 - Recorded the cloud plans' free trial lengthening from 7 to 14 days (still card-required, on both the pricing page and the billing docs) with plan prices and credits unchanged, appended the Price history row, and corrected the Strengths claim that the cloud entry tier is genuinely free, stale since the 2026-11-15 removal of the free tier.
- 2026-11-25 - Recorded main's unreleased 2026-11-25 round (the engine keeping toNullable off LAG and LEAD values ClickHouse cannot make nullable, #2871; the context loader splitting rule front-matter on every line boundary the CLI does, #2872; a core test covering nested relationship chains for column identity, #2881; dependency bumps clearing the open Dependabot alerts for soupsieve, setuptools, and hono, #2882); PyPI re-checked unchanged at 0.18.0; forks and open issues refreshed (2,128 and 241); no release since wren-v0.18.0.
- 2026-11-29 - Corrected the 2026-11-25 unreleased reading per the release-membership ruling: the component release wren-semantic-core-v0.5.2 (published 2026-11-25) ships the 2026-11-17 primary-key TO_MANY core fix (#2860) and the 2026-11-23 model-qualified identity fix (#2863), and main sits even with the tag, so those two move out of the unreleased list while the app-side 2026-11-25 fixes (#2871, #2872, #2881, #2882) stay unreleased above wren-v0.18.0 and the repository's later pushed date reads as off-main activity; PyPI stands at 0.18.0 with its 2026-11-25 as-of; forks and open issues refreshed (2,131 and 244, main newest-committed 2026-11-25).
- 2026-12-01 - Recorded the component release wren-core-py 0.8.3 (published 2026-11-30, shipping the 2026-11-23 model-qualified identity fix, #2863) and main's two commits above it (the DuckDB data-source fix for folders holding a file named main, memory, temp, or system `.duckdb`, #2876, and the version bump, #2897, both unreleased); settled the pre-flight's unknown-license finding against the repository's LICENSE file, a path-based overview (Apache-2.0 on the code paths, CC BY 4.0 on `docs/`, the AGPL-3.0 text held for possible future modules) that GitHub's detection reports as NOASSERTION, and stated its terms in the note; forks and open issues refreshed (2,134 and 244, main newest-committed 2026-11-30).
- 2026-12-03 - Recorded the 2026-12-02 fix round above wren-core-py 0.8.3 (ClickHouse scalar subquery scope in aggregate aliases, MinIO requests signed for a configurable region, CTE- and derived-table-multiplied aggregates flagged in the agent), five commits above the tag with main newest-committed 2026-12-02; forks refreshed (2,136).
- 2026-12-08 - Recorded release wren-v0.18.1 (published 2026-12-08, notes dated 2026-12-07: the recorded 2026-11-23 to 12-07 fixes above wren-v0.18.0 shipped together, plus the SecretStr fingerprinting fix #2895, the lockfile security patches, and the docs link fixes, with the numeric CLAC threshold comparison #2894 inside the tag's range though absent from its changelog; main even with the tag); PyPI (wrenai) at 0.18.1 across 22 releases, forks and open issues refreshed (2,139 and 238).
- 2026-12-08 - Full rotation re-verification: every cited URL re-fetched and intact (the repository and README still at 22-plus data sources, the LICENSE overview, the releases feed, pull requests #2821, #2851, and #2863, both component-tag compares, the pricing page, the billing docs, the docs portal quoting 17.8k stars and SOC 2 Type II, both PyPI endpoints, and the HN search); corrected the Pricing section's LDAP/AD and OIDC line to a paid add-on on Enterprise Cloud that Enterprise Plus includes, per the pricing page's own sentence; corrected the community-footprint sentence to a title search's three threads, since the keyword search's thousand-plus matches are mostly substring false positives; restated the Status chain against the current compares (main even with wren-v0.18.1, eight commits above wren-core-py-v0.8.3 and nine above wren-semantic-core-v0.5.2, all shipped); forks refreshed (2,138); no price change.
- 2026-12-10 - Recorded main's unreleased 2026-12-10 round above wren-v0.18.1 (four commits: Apache Pinot added as a data source, #2898; each relationship path of a calculated field joined under its own alias, #2921; role-playing relationships planned to the same model, #2906; and the PR cache cleanup workflow removed, #2923, CI-only); forks and open issues refreshed (2,142 and 235); no release since wren-v0.18.1.
- 2026-12-11 - Recorded main's unreleased 2026-12-11 fix above wren-v0.18.1 (ClickHouse's `?secure=on` query parameter no longer disabling TLS, #2889, main five commits above the tag); forks and open issues refreshed (2,143 and 229); no release since wren-v0.18.1.
- 2026-12-15 - Full rotation re-verification plus commit recording: recorded main's unreleased 2026-12-15 commit above wren-v0.18.1 (the wren fix accepting a comment after the terminating semicolon, #2911, main six commits above the tag, fourteen above wren-core-py-v0.8.3 and fifteen above wren-semantic-core-v0.5.2); every cited URL re-fetched through the day's liveness batch with the compare endpoints, releases feed, and repository endpoint re-read through the authenticated API, the pull objects and release-tag objects standing from their earlier reads; the pricing page's LDAP/AD and OIDC add-on sentence re-read unchanged (fetched 2026-12-15); forks and open issues refreshed (2,150 and 231); no release since wren-v0.18.1.
- 2026-12-16 - Recorded main's unreleased 2026-12-16 round above wren-v0.18.1 (snapshot parquet files registered before the mdl loads, #2910; `wren genbi open` supporting HTTP byte-range requests and `--host`, #2919; beside the LangChain-example and OSS-introduction docs commits), main ten commits above the tag, eighteen above wren-core-py-v0.8.3 and nineteen above wren-semantic-core-v0.5.2; forks and open issues refreshed (2,150 and 233); no release since wren-v0.18.1.

## See also

- [Context7](../context7/index.md) - the docs-injection sibling on the same delivery axis
- [qmd](../qmd/index.md) - the local-search contrast for knowledge bases
- [Vanna](../vanna/index.md) - the archived text-to-SQL RAG ancestor of the data-semantics column
- [Context Engines Feature Matrix](../context-engines-feature-matrix/index.md) - the category comparison this note joins
- [MCP](../../protocols/mcp/index.md) - the protocol behind its agent delivery

## References

- https://github.com/Canner/WrenAI - repository: README, architecture, open-core split, license badge
- https://raw.githubusercontent.com/Canner/WrenAI/main/LICENSE - the path-based license overview: Apache-2.0 on the code paths and root files, CC BY 4.0 on `docs/`, the AGPL-3.0 text held for possible future modules, per-package manifests authoritative for published artifacts; a custom overview, so GitHub's detection reports NOASSERTION (re-fetched 2026-12-08) <!-- preflight-license: unknown -->
- https://api.github.com/repos/Canner/WrenAI - forks, open issues, creation and push dates as of 2026-12-08 (stars kept at the 2026-10-18 baseline)
- https://api.github.com/repos/Canner/WrenAI/releases - wren-v0.18.1 published 2026-12-08 (the fix release above) after wren-v0.18.0 published 2026-11-10 (the served project-bound agent and governed MCP context layer) and wren-v0.17.1 on 2026-10-30, plus the component release train now carrying wren-semantic-core-v0.5.2 of 2026-11-25 (re-fetched 2026-12-08)
- https://api.github.com/repos/Canner/WrenAI/releases/tags/wren-semantic-core-v0.5.2 - the component release notes: the model-qualified identity fix (#2863) and the primary-key TO_MANY core fix (#2860) (re-fetched 2026-12-08)
- https://api.github.com/repos/Canner/WrenAI/compare/wren-semantic-core-v0.5.2...main - main nine commits above the component tag on 2026-12-08, all shipped inside wren-v0.18.1 (fetched 2026-12-08)
- https://api.github.com/repos/Canner/WrenAI/releases/tags/wren-core-py-v0.8.3 - the component release published 2026-11-30 carrying the model-qualified identity fix (#2863), published 2026-11-30 with notes dated 2026-11-25 (re-fetched 2026-12-08)
- https://api.github.com/repos/Canner/WrenAI/compare/wren-core-py-v0.8.3...main - main eight commits above the tag on 2026-12-08, all shipped inside wren-v0.18.1 (fetched 2026-12-08)
- https://api.github.com/repos/Canner/WrenAI/releases/tags/wren-v0.18.1 - the 0.18.1 release notes: the eight fix entries, the lockfile security patches, and the docs link fixes (fetched 2026-12-08)
- https://api.github.com/repos/Canner/WrenAI/compare/wren-v0.18.1...main - main even with the wren-v0.18.1 tag on 2026-12-08 (fetched 2026-12-08)
- https://api.github.com/repos/Canner/WrenAI/pulls/2821 - the Ossie import/export merge: Apache Ossie joining dbt and OpenMetadata under one `wren context import` command (fetched 2026-10-24; re-fetched intact 2026-12-08)
- https://www.getwren.ai/pricing - the credit tiers, quotas, and Enterprise feature gates (re-fetched 2026-12-08: Essential $179, Enterprise $559 with LDAP/AD and OIDC as a paid add-on, Enterprise Plus quoted by sales, the free tier still gone, MCP server in Essential, card-required 14-day trial)
- https://docs.getwren.ai/cp/guide/account/billing - the billing docs confirming the card-required 14-day trial (7-day through the 2026-11-21 check), the 20 free monthly credits as a paid-plan perk expiring each month, and the unlimited users-and-projects line (re-fetched 2026-12-08)
- https://docs.getwren.ai/ - the docs portal: editions, the SOC 2 Type II claim, and the 17.8k star line (re-fetched 2026-12-15)
- https://pypi.org/pypi/wrenai/json - CLI and SDK version 0.18.1 across 22 releases (re-fetched 2026-12-08)
- https://pypi.org/pypi/wren-core-py/json - the engine package at 0.8.3 across 18 releases (re-fetched 2026-12-08)
- https://api.github.com/repos/Canner/WrenAI/pulls/2851 - the 2026-11-23 fix rejecting unresolved columns in MDL-only scopes during offline SQL planning, merged 2026-11-23 and shipped in wren-v0.18.1 (re-fetched 2026-12-08)
- https://api.github.com/repos/Canner/WrenAI/pulls/2863 - the 2026-11-23 fix preserving model-qualified column identity across relationship projections, merged 2026-11-23 and shipped in wren-semantic-core-v0.5.2 and wren-core-py 0.8.3 (re-fetched 2026-12-08)
- https://raw.githubusercontent.com/Canner/WrenAI/main/README.md - the full README: mechanism, comparison table, Git Sync, open-core terms (re-fetched 2026-12-08)
- https://hn.algolia.com/api/v1/search?query=WrenAI&tags=story&hitsPerPage=4&restrictSearchableAttributes=title&typoTolerance=false - the community-footprint check as of 2026-12-08: three title matches, the largest at 6 points; the unrestricted keyword query (hitsPerPage=8, cited since 2026-10-10) still reads 1,051 matches, mostly substring false positives (both fetched 2026-12-08)
- https://www.getwren.ai/pricing - the LDAP/AD and OIDC sentence re-read unchanged: not included in Enterprise Cloud, a paid add-on with Enterprise Plus including them (re-fetched 2026-12-15)
- https://api.github.com/repos/Canner/WrenAI/compare/wren-v0.18.1...main - the six commits above wren-v0.18.1 re-read through the authenticated API (fetched 2026-12-15)
