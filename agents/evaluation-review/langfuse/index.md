---
title: Langfuse
created: 2026-09-16
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, evaluation, observability, llm-as-judge]
readability: 3
audience_notes: >
  Engineers who need production-grade tracing and evaluation for LLM applications and agents under a license their employer will accept.
  Assumes you know what a trace, an LLM-as-judge eval, and open core mean.
---

Langfuse is an open-source (MIT core) observability and evaluation platform for LLM applications and agents, covering tracing, LLM-as-judge and human evaluation, prompt management, and datasets and experiments, self-hostable or consumed as Langfuse Cloud, and part of ClickHouse since January 2026.

**Langfuse is the MIT-licensed observability and evaluation column the category lacked, and its open-core boundary is drawn in the filesystem: MIT outside the `ee/` directories, proprietary inside them.**

## What it is

A self-hostable web platform (Docker Compose locally, Kubernetes templates for production) or Langfuse Cloud, instrumented through Python and JS SDKs, OpenTelemetry, an LLM gateway such as LiteLLM, or the docs' 100-plus library and framework integrations.
Traces, sessions, users, and costs land in a UI where agents render as graphs; evaluation attaches to the same data through managed LLM-as-judge evaluators, custom code evaluators, user feedback, manual annotation queues, and custom score APIs.
Prompt management versions and deploys prompts with server and client caching, a playground iterates on them, and datasets and experiments run pre-deployment evaluations against them.
Made by Langfuse (YC W23), acquired by ClickHouse in January 2026, with the root LICENSE copyright now reading ClickHouse, Inc.

## Status

Mature and busy: 35,785 stars, 3,984 forks as of 2026-10-13 (captured once at note level; the chart is the live signal), created 2023-05-18, pushed 2026-12-28 (a side-branch push with the default branch's latest commits still its 2026-12-27 pair: the v4.106.0 release commit and a field-mapping update, PR 22972, after the 2026-12-25 tRPC test startup loading only the required routers, PR 22965, the shared server barrel kept out of query modules, PR 22964, client tests run on Bun with the test manifests removed, PR 22922, and a five-update rust-dependencies bump in the AI gateway, PR 22960, after 2026-12-24: idle sessions dispatched as session jobs on the events dispatcher with their dispatch activity recorded in Redis, PR 22836, after 2026-12-23: an opt-in active-replica wait for new ClickHouse migrations, PR 22596, saved log Y-axes for continuous dashboards, PR 22776, missing-value filters for dashboards and traces, PR 22720, the Codex gateway key stored in ~/.codex/.env, PR 22816, and code evaluators testable on a session, PR 22812, after 2026-12-22: brand logo pills in the virtual-servers empty state, PR 22845, after 2026-12-18: an fflate dependency bump, PR 22603, virtual MCP servers added to the AI gateway, PR 22510, a query-ast fix scoping a right join's tables in their filtering ON, PR 22304, and top-bar hairline and alignment fixes, after 2026-12-17: agents browsable and native views filterable, PR 21815, the Topics 2D map laid out on a second thread where the worker does not ingest, PR 21764, the AI-gateway key dialog showing the missing-field hint and the required spend budget, PR 22282, Halo prompts hidden when AI features are off, PR 22285, and the gateway setup docs gaining the Codex daemon restart step, PR 22302, after 2026-12-16: duplicate Topics leaves merged with an LLM judge as an experimental feature and per-label maps carried label by label, after 2026-12-15: auto-approval mode for Halo conversations, PR 22071, Topics facet labels for experimental projects with label-free per-label names, PR 22085, and clustering embeddings passed to the native fit as binary, PR 22091, after the 12-14 fixes: a distinct 401 returned when a gateway request carries no credential, PR 22084, and stored widget filters kept on unrelated public API patches, PR 21683, after the 12-12 commit: pricing gpt-6.3-astra into the built-in model tables and removing the retired gpt-5 and o3 models, PR 21907, after the 12-11 batch: signed-in sessions resolved through the RBAC ContextResolver, PR 21901, authorization contexts for ephemeral credentials, PR 21782, API-key permission sets shown in the project table, PR 20360, Microsoft Agent Framework invoke_agent spans counted as agent runs, PR 21955, and the payment-overdue banner shown to every organization member, PR 21959, after the 12-10 batch: topics grouped by parent topic or category label in the treemap and scatter, PR 21868, an option silencing alert recovery notifications, PR 21872, skill file count and total size exported in the core data export, PR 21884, plan-gated settings and pages shown locked with a banner, PR 21865, dashboards plotting counts with ratios and explaining grouping limits, PR 21875, and dark-mode contrast restored on Halo CTA links, PR 21900, after the 12-08 commits: Topics cluster names computed in parallel with one failed name kept from failing the refit, the neighbour graph built from an f32 cosine kNN, the cluster-naming output token limit raised to 4096, trace transcript max characters made configurable in events dispatch, and trace-level agent evaluator templates with trace target defaults, after 12-04: a billing plan picker with a cancel flow that says what is lost, PR 21094, Topics ranked by cross-facet match share with matching clusters named on the map, ClickHouse writing events batch export files, PR 21442, the events field map compiled through the AST, PR 21565, and widget charts rendered natively in the in-app agent drawer, PR 21531, after 12-02 and 12-03: Topics map URL parameters aligned with public API map IDs, PR 21412, a bound on Postgres connections in web server tests, PR 21262, the trace rule filter builder limited to supported columns and operators, PR 21353, the session trace list read from events_core, PR 21394, billable units compiled through the AstView driver, PR 21263, numeric metadata equality in the search bar, PR 21327, and OCI links withheld for media that could run script, PR 20709, after 2026-11-30 and 12-01: cross-facet filtering and map-scoped persistence in the Topics Scatter view, PR 21082, native OTEL shadow processing stages measured in the worker, PR 21176, a ClickHouse replica wait between dependent migrations, PR 21153, the v4.90.0 release, a UBI Node.js pin in the Docker image, PR 21216, and release CI letting main advance after preflight unless new migrations land, PR 21210, after 2026-11-28 and 11-29: Topics toolbar filters unified on the `topics.<Facet>` fields, canonical facet ordering enforced in the UI, Topics summary clustering capped at a 10,000-item random sample with 300-second fits allowed, and the release pipeline moved to GitHub Actions with a scoped App token, after the 2026-11-27 evals gallery score-chip fix and 2026-11-26 commits adding response guardrails for JSON and SSE outputs in the AI gateway and JWT authentication for ClickHouse Cloud), with v4.106.0 (2026-12-27, the train's newest as of 2026-12-28, the datasets web router decoupled from the dataset service strategy flags and worker session rules matched and buffered) after v4.105.0 (2026-12-24, the ClickHouse progress readout on multi-query charts and persisted environment filters on the web) after v4.104.0 (2026-12-23) after v4.103.0 (2026-12-22) after v4.101.0 and v4.100.0 (both 2026-12-17: the v4.100.0 billing switch moving a migrated organization to ClickHouse billing at its start and dashboard number tiles colored by configured thresholds, the v4.101.0 fixes applying FINAL only to the table it is written on and keeping top-level text beside tool calls in normalized IO) after v4.99.0 (2026-12-15, the 12-11 through 12-15 batch packaged, from the RBAC ContextResolver session resolution and ephemeral-credential authorization contexts through the gpt-6.3-astra pricing entry and the 12-15 Halo and Topics facet work) and v4.98.0 (2026-12-11, plan-locked settings and pages shown locked with a banner naming the plan that lifts the limit, Traces made the only tracing setup, a suggested next step after a first trace, empty Sessions and Users pages saying what is missing, and database migrations gated on maintainer review) and v4.97.0 (2026-12-10, billing telling users redeemed credits are not shown in billing settings, topics max input characters raised to 800k with context-window overflows tracked, and the 12-10 batch's remaining features) and v4.96.0 (2026-12-10, the 12-08 commit set packaged: trace transcript max characters configurable in events dispatch, the topics cluster-naming output limit raised to 4096, and the neighbour graph built from an f32 cosine kNN) after v4.95.0 (2026-12-08, trace-level agent evaluator templates and trace target defaults, configurable trace transcript max characters, Topics filtering Open in Tracing to root observations, and cluster-naming fixes computed in parallel over an f32 cosine kNN neighbour graph) after v4.94.0 (2026-12-04, model access policies in the AI gateway, a confirmation before a trace or session goes public, metadata keys as tracing table columns, the Topics processing schedule stated per cluster, and the S3 event bucket encrypted) after v4.93.0 (2026-12-03, query plumbing: billable units compiled through the AstView driver, a slim by-id observation existence read, GROUP BY ROLLUP and CUBE, and numeric equality on metadata in the search bar) after v4.92.0 (2026-12-02, SCIM groups in the API and UI, a `LANGFUSE_UI_HIDE_BOOK_A_CALL` customization flag, plan activation shown after checkout, decision models started on trace messages, non-ASCII words allowed in keyword-list guardrails, and built-in Topics facet updates with an optional backfill) and v4.91.0 (2026-12-01, Topics cross-facet filtering in the Scatter view, a global Topics processing toggle and rule roster in settings, live maps and snapshots deletable, OTEL shadow decode and assembly CPU time measured, and evaluator-setup feedback prompts) after v4.90.0 (2026-11-30, a billable-units view in dashboards, Metrics API v2, MCP and monitors, a user spend budget indicator on the AI-gateway overview header, Topics stable IDs in filters and the Topics transcript opened to beta users, AWS IAM role auth for Bedrock connections and guardrails, and a scoped GitHub App token for production branch promotion) and v4.89.0 (2026-11-30, the AI gateway's response guardrails for JSON and SSE outputs, projected billable units in Topics map cost estimates, and a bounded trace-access lookup) after v4.88.0 (2026-11-26, organizations and instances able to disable public trace and session sharing, a redact guardrail action in the AI gateway, MCP spans recording client capabilities and extensions, and the onboarding API key created as a named Developer key) and v4.87.0 (2026-11-26, the evaluated observation marked in the sample trace view, AI-gateway requests blocked or logged when their last turn matches a guardrail, a reset-budget action for users and API keys, and Topics summary rate-limit backoff) after v4.86.0 (2026-11-24, charts rendered inline as an MCP App, tool calls read from OpenAI Responses output items in the native path, and a tool-column ingestion normalization fix) and v4.85.0 (2026-11-24, Stripe metering from the billable units ledger, a self-serve enterprise trial redeemed by coupon code, trace evaluator testing and trace rule management on the server, and Topics and events dispatch on self-hosted instances) after v4.84.0 (2026-11-23, organization-wide spend budgets in the AI gateway, the billable-events ledger shipped as a ClickHouse migration, the member role hierarchy replaced by an ownership rule, opt-in native OpenTelemetry direct processing, organization-scoped model definitions, and a batchCreateAnnotationQueueItems MCP tool) and v4.83.0 (2026-11-19, a Topics scatter view replacing the list, per-key spend limits and per-user budgets in the AI gateway, IAM role auth for Bedrock connections, and the MCP server moving to the 2026-07-28 protocol revision with a batchCreateScores tool) and v4.82.0 (2026-11-17, audit logs read from ClickHouse, API-key presets renamed, an SSRF fix in GitHub Enterprise SSO, and evals pausing an LLM connection on provider 429s instead of retrying in-call) and v4.81.0 (2026-11-16, Google Vertex AI added as an AI-gateway provider, Gemini decision models in evaluators, dataset items filterable by status, and Topics snapshots with on-demand map refresh) after v4.80.0 (2026-11-13) and v4.79.0 (2026-11-12) and v4.78.0 (2026-11-10) and v4.77.0 (2026-11-09) after v4.76.0 (2026-11-05), v4.75.0 (2026-11-04), v4.74.0 and v4.73.0 (both 2026-11-03), and v4.72.0 (2026-10-29), as of 2026-12-28.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=langfuse/langfuse&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=langfuse/langfuse&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=langfuse/langfuse&type=date&legend=top-left" />
</picture>

Announced ClickHouse acquisition landed on Hacker News on 2026-01-17 with 220 points, and the README says the team doubled in the six months before it.
**Three years old, the largest community in this category, and now owned by a database vendor whose observability stack it slots into.**

## Strengths

- The most permissive core license in the observability tier: MIT lets you self-host, modify, and even sell what ELv2-licensed rivals reserve.
- The full loop in one platform: tracing, evaluation, prompt management, datasets, and experiments, natively integrated rather than bolted together.
- OpenTelemetry-based ingestion keeps exit costs visible, and an agent skill, CLI, and MCP server let coding agents work with it directly.
- Real production pull: the pricing page names Canva, Twilio, Ramp, and Khan Academy, and the docs ship an interactive demo project.

## Cautions

- The `ee/` split is structural: SSO, RBAC depth, and other enterprise features live in proprietary modules, so "MIT" describes the core, not the edges.
- Ownership changed hands, and the acquisition thread carries the standard open-core worries ("fine as long as all these open source projects stay open source") alongside consolidation takes about data vendors absorbing observability.
- Cloud billing counts every trace, observation, and score as a unit, then charges $8 per 100k beyond the plan allowance, so high-volume tracing bills creep.
- OTel-ingested cost aggregates had a cache-accounting bug: the generic GenAI usage extractor missed the official `gen_ai.usage.cache_write.input_tokens` alias, so cache-write tokens were double-counted into input sums and priced at zero; the fix merged on 2026-09-07 (PR 17129) and first shipped in v4.34.0 (2026-09-11), the issue itself closed 2026-09-14, so only builds older than v4.34.0, and traces backfilled across that window, carry the skew.
- It observes applications you instrument, not coding sessions a harness already wrote, so it does not answer this blog's session-analytics questions.

## Pricing

Self-hosted: free, MIT core, with the `ee/` directories under their separate license.
Langfuse Cloud as of 2026-12-03: Hobby free (50k units/month, 30-day retention), Core $29/month, Pro $199/month (Teams add-on $300/month), Enterprise $2,499/month, plus graduated overage from $8 down to $6 per 100k units.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | Langfuse Cloud | Baseline: Hobby free (50k units/mo, 30-day retention), Core $29/mo, Pro $199/mo (Teams add-on $300/mo), Enterprise $2,499/mo, graduated overage from $8 down to $6 per 100k units; self-hosted core free (MIT). Re-verified unchanged 2026-09-25. | [langfuse.com/pricing](https://langfuse.com/pricing) |

## Compared to

- [Phoenix](../phoenix/index.md): the closest feature peer; choose Langfuse when the MIT core matters and you want prompt management built in, Phoenix for OpenInference instrumentation breadth and the Arize AX upgrade path, remembering Phoenix's core is ELv2.
- [deepeval](../deepeval/index.md): a pytest-style framework that gates CI on eval failures; choose it when the eval suite must block merges, Langfuse when production traces need evaluating and the team lives in a dashboard.
- LangSmith: the commercial incumbent; a Launch HN commenter described rejecting it over coupling concerns with the vendor's framework, which is the independence argument Langfuse runs on.

## Bottom line

**Recommended for teams that want production tracing, evaluation, and prompt management in one self-hostable platform under a permissive license, accepting open-core edges and ClickHouse ownership.**
Not for pytest-style CI gating (use deepeval) or for observing coding-agent sessions a harness already wrote on disk (that is the session-analytics category's job).

## Changes

- 2026-09-16 - Created.
- 2026-09-18 - Recorded the v4.38.0 release and refreshed repository counts.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-25 - Recorded the v4.45.2 release and refreshed repository counts; cloud pricing re-verified unchanged.
- 2026-10-03 - Recorded the v4.50.0 release (2026-10-02) and refreshed repository counts.
- 2026-10-06 - Recorded the v4.51.0 release (2026-10-05) and refreshed repository counts.
- 2026-10-07 - Added the langfuse/langfuse star history chart to the Status section.
- 2026-10-07 - Recorded the v4.52.0 and v4.53.0 releases (both 2026-10-06) and refreshed repository counts.
- 2026-10-08 - Recorded the v4.54.0 release (2026-10-07) and refreshed repository counts.
- 2026-10-09 - Recorded the v4.55.0 release (2026-10-08) and refreshed repository counts.
- 2026-10-10 - Recorded the v4.56.0 release (2026-10-09) and refreshed repository counts; cloud pricing re-verified unchanged.
- 2026-10-13 - Recorded the v4.57.0 release (2026-10-12) and refreshed repository counts.
- 2026-10-13 - Recorded the v4.58.0 release (2026-10-13) and refreshed repository counts.
- 2026-10-16 - Recorded the v4.59.0 (2026-10-14) and v4.60.0 (2026-10-15) releases and refreshed the activity line.
- 2026-10-17 - Recorded the v4.61.0, v4.62.0, and v4.63.0 releases (all 2026-10-16), and added the OTel cache-write accounting caution from the flagged issue 17117 (reported 2026-09-07, closed by the fix 2026-09-14).
- 2026-10-18 - Sharpened the cache-accounting caution with the fix's landing: merged 2026-09-07 (PR 17129), first shipped in v4.34.0 (2026-09-11), issue closed 2026-09-14, so the caution now names the exact safe build.
- 2026-10-21 - Recorded the v4.64.0 (2026-10-19) and v4.65.0 and v4.66.0 (both 2026-10-20) releases and refreshed the activity line.
- 2026-10-23 - Recorded the v4.67.0 (2026-10-21) and v4.68.0 (2026-10-22) releases and refreshed the activity line.
- 2026-10-25 - Recorded the v4.69.0 (2026-10-23) and v4.70.0 (2026-10-24) releases and refreshed the activity line.
- 2026-10-27 - Recorded the v4.70.1 release (2026-10-26) and refreshed the activity line.
- 2026-10-28 - Recorded the v4.71.0 release (2026-10-27) and refreshed the activity line.
- 2026-10-30 - Recorded the v4.72.0 release (2026-10-29) and refreshed the activity line.
- 2026-11-05 - Recorded the v4.73.0 and v4.74.0 releases (both 2026-11-03) and the v4.75.0 release (2026-11-04) and refreshed the activity line.
- 2026-11-07 - Recorded the v4.76.0 release (2026-11-05) and refreshed the activity line.
- 2026-11-11 - Recorded the v4.77.0 (2026-11-09) and v4.78.0 (2026-11-10) releases and refreshed the activity line.
- 2026-11-13 - Recorded the v4.79.0 release (2026-11-12) and refreshed the activity line.
- 2026-11-14 - Recorded the v4.80.0 release (2026-11-13, ClickHouse query parameters sent in the request body by default and Google AI Studio added as an AI-gateway provider) and refreshed the activity line (the default branch moved 2026-11-13 with Topics snapshots and on-demand map refresh, the repository-level 2026-11-14 push being side-branch activity).
- 2026-11-18 - Recorded the v4.81.0 (2026-11-16, Google Vertex AI as an AI-gateway provider, Gemini decision models in evaluators, dataset-item status filters, Topics snapshots and on-demand refresh) and v4.82.0 (2026-11-17, audit logs read from ClickHouse, the API-key preset rename, an SSRF fix in GitHub Enterprise SSO configuration, and evals pausing a connection on provider 429 instead of retrying in-call) releases and refreshed the activity line.
- 2026-11-20 - Recorded the v4.83.0 release (2026-11-19, a Topics scatter view replacing the list, per-key spend limits and per-user budgets in the AI gateway, IAM role auth for Bedrock connections, and the MCP server moving to the 2026-07-28 protocol revision with a batchCreateScores tool) and refreshed the activity line (the default branch's latest commit 2026-11-20).
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched and live (repository, LICENSE, README, docs, pricing page with every tier and the graduated overage unchanged, release line, the cache-accounting issue and fix, the v4.34.0 tag, and the three HN threads), pushed date moved to 2026-11-21, v4.83.0 still the newest release.
- 2026-11-22 - Refreshed the activity line: pushed date moved to 2026-11-22 with the billable-units work landing on the default branch (an org endpoint exposing billable units per project, the org usage breakdown reading from the ledger, and tRPC sign-in 401s logged at debug level on 2026-11-21, then continued-topic naming on 2026-11-22); v4.83.0 still the newest release.
- 2026-11-24 - Recorded the v4.84.0 release (2026-11-23, organization-wide spend budgets in the AI gateway, the billable-events ledger shipped as a ClickHouse migration, the member role hierarchy replaced by an ownership rule, opt-in native OpenTelemetry direct processing, organization-scoped model definitions, and a batchCreateAnnotationQueueItems MCP tool) and refreshed the activity line (the default branch's latest commit 2026-11-23); cloud pricing re-verified unchanged.
- 2026-11-25 - Recorded the v4.85.0 and v4.86.0 releases (both 2026-11-24: Stripe metering from the billable units ledger, a self-serve enterprise trial by coupon code, trace evaluator testing and trace rule management, and Topics on self-hosted instances; then inline charts as an MCP App, OpenAI Responses tool-call reading in the native path, and a tool-column ingestion fix) and refreshed the activity line (the default branch's latest commit 2026-11-24).
- 2026-11-27 - Recorded the v4.87.0 and v4.88.0 releases (both 2026-11-26: the evaluated observation marked in the sample trace view, AI-gateway last-turn guardrail blocking, and a reset-budget action; then organization-level disabling of public trace and session sharing, a redact guardrail action, MCP client capabilities on MCP spans, and a named Developer onboarding key) and refreshed the activity line (the default branch's latest commit 2026-11-27).
- 2026-11-29 - Refreshed the activity line: the default branch moved 11-28 and 11-29 (Topics toolbar filter unification, canonical facet ordering, summary clustering capped at a 10k sample with 300-second fits, and the release pipeline moved to GitHub Actions); v4.88.0 still the newest release.
- 2026-12-01 - License provenance: the root LICENSE re-read (MIT Expat core with the ee/ carve-out, ClickHouse, Inc. copyright), resolving the pre-flight's unknown-license finding.
- 2026-12-01 - Rotation re-verification: every cited URL re-fetched and live (repository, LICENSE, README, docs, the pricing page with every tier and the graduated overage unchanged, and the release line), recorded the v4.89.0 and v4.90.0 releases (both 2026-11-30), and refreshed the activity line: pushed moved to 2026-12-01 with the default branch's 11-30 and 12-01 commits (Topics Scatter filtering, OTEL shadow-stage metrics, a ClickHouse replica wait, and release CI).
- 2026-12-03 - Rotation re-verification: every cited URL re-fetched and live (repository, LICENSE, README, docs, the pricing page with every tier and the graduated overage unchanged, the release line, the cache-accounting issue, fix, and v4.34.0 tag, and the three HN threads), recorded the v4.91.0 and v4.92.0 releases (2026-12-01 and 2026-12-02) and refreshed the activity line: pushed moved to 2026-12-03 with the default branch's 12-02 and 12-03 commits.
- 2026-12-05 - Recorded the v4.93.0 and v4.94.0 releases (2026-12-03 and 12-04) and refreshed the activity line: the default branch moved to 2026-12-04 (billing plan picker and cancel flow, Topics ranked by cross-facet match share, ClickHouse-written batch export files), the repository-level 2026-12-05 push landing off main.
- 2026-12-09 - Recorded the v4.95.0 release (2026-12-08: trace-level agent evaluator templates and trace target defaults, configurable trace transcript max characters, Topics filtering Open in Tracing to root observations, and cluster-naming fixes) and refreshed the activity line: the default branch moved to 2026-12-08, the repository-level 2026-12-09 push landing off main.

- 2026-12-11 - Recorded the v4.96.0 and v4.97.0 releases (2026-12-10) and the default branch's 12-10 batch (topics grouped by parent label, alert recovery notifications silencable, plan-gated settings shown locked).
- 2026-12-12 - Recorded the v4.98.0 release (2026-12-11: plan-locked settings shown locked with the lifting plan named, Traces the only tracing setup, a next step offered after a first trace, empty-page guidance, migration maintainer review) and refreshed the activity line: pushed moved to 2026-12-12 with the gpt-6.3-astra pricing commit (PR 21907) after the 12-11 batch.
- 2026-12-13 - Refreshed the activity line: pushed moved to 2026-12-13 on a side-branch push with the default branch's latest commit still the 12-12 gpt-6.3-astra pricing commit (PR 21907); v4.98.0 still the newest release.

- 2026-12-16 - Recorded v4.99.0 (2026-12-15, the 12-11 through 12-15 batch packaged) and refreshed the activity line: pushed moved to 2026-12-16 with the experimental Topics LLM-judge duplicate-leaf merge and per-label map work.
- 2026-12-19 - Recorded the v4.100.0 and v4.101.0 releases (both 2026-12-17: the ClickHouse billing switch at a migrated organization's start, threshold-colored dashboard number tiles, FINAL applied only to its own table, and top-level text kept beside tool calls in normalized IO) and refreshed the activity line: pushed moved to 2026-12-18 with virtual MCP servers in the AI gateway (PR 22510).
- 2026-12-20 - Refreshed the activity line: pushed moved to 2026-12-20 on a side-branch push with the default branch's latest commit the 12-18 fflate dependency bump (PR 22603); v4.101.0 still the newest release.

- 2026-12-23 - Refreshed the activity line: pushed moved to 2026-12-23 with the default branch's 12-22 and 12-23 batch (the opt-in active-replica wait for new ClickHouse migrations, saved dashboard log Y-axes, missing-value filters, the Codex gateway key moved into ~/.codex/.env, and code evaluators testable on a session), and the release train's head moved to v4.103.0 (2026-12-22).

- 2026-12-25 - Refreshed the activity line: the default branch moved 2026-12-24 with the worker session-jobs dispatch pair (PR 22836), and the release train moved to v4.105.0 (2026-12-24) after v4.104.0 (2026-12-23).
- 2026-12-27 - Refreshed the activity line: the default branch moved 2026-12-27 with the v4.106.0 release commit and a field-mapping update (PR 22972), and the release train moved to v4.106.0 (2026-12-27, the datasets router decoupling and the worker session-rules match).
- 2026-12-28 - Refreshed the activity line: pushed moved to 2026-12-28 on a side-branch push with the default branch unchanged at its 12-27 v4.106.0 commits; v4.106.0 still the newest release.

## See also

- [Phoenix](../phoenix/index.md) - the closest peer and the license contrast that decides between them
- [deepeval](../deepeval/index.md) - the eval-framework alternative when the gate is CI
- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins
- [Hamel Husain](../../people-and-publications/hamel-husain/index.md) - the eval-driven methodology these platforms implement

## References

- https://github.com/langfuse/langfuse - repository, description, stars and forks, pushed date as of 2026-10-13
- https://raw.githubusercontent.com/langfuse/langfuse/main/LICENSE - MIT core, the `ee/` carve-out, and the ClickHouse, Inc. copyright (re-read 2026-12-01, reported by GitHub as NOASSERTION) <!-- preflight-license: unknown -->
- https://raw.githubusercontent.com/langfuse/langfuse/main/README.md - feature set, self-hosting, integrations, and the January 2026 ClickHouse note
- https://langfuse.com/docs - platform overview, OTel basis, evaluation methods, agent skill, CLI, and MCP server
- https://langfuse.com/pricing - cloud tiers, billable units, graduated overage, self-host FAQ, named customers
- https://github.com/langfuse/langfuse/releases - release cadence evidence (v4.51.0 through v4.56.0)
- https://github.com/langfuse/langfuse/issues/17117 - the OTel cache-write token accounting bug (reported 2026-09-07, closed 2026-09-14) behind the caution
- https://github.com/langfuse/langfuse/pull/17129 - the cache-write normalization fix (merged 2026-09-07)
- https://github.com/langfuse/langfuse/releases/tag/v4.34.0 - the first release carrying the fix (2026-09-11), confirmed by tag containment
- https://news.ycombinator.com/item?id=46656552 - the acquisition thread, 220 points, with the open-core and consolidation concerns
- https://news.ycombinator.com/item?id=42441258 - the 2024 Launch HN thread, 215 points, including the LangSmith comparison
- https://news.ycombinator.com/item?id=37310070 - the 2023 Show HN thread, 143 points
