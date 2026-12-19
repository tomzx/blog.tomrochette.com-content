---
title: Arc Kit
created: 2026-10-13
updated: 2026-12-19
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, spec-driven-development, governance, enterprise-architecture, llm=glm-5.4]
readability: 3
audience_notes: >
  Enterprise and government architects who want lifecycle governance commands inside their coding agent instead of a document template library.
  Assumes you know what a spec-driven workflow is and what an architecture review board expects.
---

Arc Kit is a solo-maintained, MIT-licensed governance harness for enterprise architecture: 76 lifecycle commands packaged as a Claude Code plugin (with Gemini, Copilot, Codex, OpenCode, Mistral, and Kimi Code formats) that turn strategy, requirements, design, delivery, and assurance work into structured, citation-marked drafts.

**Its bet is that governance is a command surface: where this category's other members spec the software, Arc Kit specs the institution around it, from HM Treasury business cases to Wardley Maps to HLD and DLD design reviews.**

## What it is

A command catalog plus templates, scripts, and bundled MCP servers (AWS Knowledge, Microsoft Learn, Google Developer Knowledge, and UK public-sector scrapers), created by a UK-public-sector-background maintainer in October 2025.
Claude Code is the premier platform (autonomous research agents, automation hooks, automatic marketplace updates, with the standalone `arckit-claude` marketplace now the recommended install); the same 76 commands ship as a Gemini CLI extension, Copilot prompt files, a Mistral extension, Kimi Code skills, and Codex and OpenCode formats, plus an experimental Google Antigravity plugin since v6.25.0.
The catalog covers architecture principles, stakeholder analysis, Orange Book risk, Green Book business cases, requirements with ERD and GDPR checks, build-versus-buy research, Wardley Mapping, Mermaid diagrams, vendor RFPs, formal design reviews, ServiceNow design, requirements traceability, and inline citation markers for external documents.
A plugin system composes regional and sector overlays, twenty optional plugins by the README's count as of 2026-12-04 (community-contributed overlays among them: the Netherlands, UK legacy-IT and food-sector, agent-architecture, O-AA, arc42, and repo packs among the newer), from the EU, UAE, France, Austria, and Canada to Australia and USA federal packs, NHS clinical safety, UK finance, Australian energy, and TOGAF ADM, and every artifact carries a provenance record of the model and effort level that produced it; the project also ships an Open Badges certification program.

## Status

Active and growing: 2,255 stars, 283 forks, and 23 open issues as of 2026-10-14, created 2025-10-14 with its default branch last committing 2026-12-16 (the /arckit:pages fixes: only this run's hook output counting in Pages, and the site saying when it has not built the site and why), pushed_at 2026-12-18 from a side-branch push, effectively solo (95 of the last 100 commits), with release v6.28.0 (2026-12-14) the newest: nine experimental commands in the optional `arckit-uk-moj` overlay help Ministry of Justice teams draft the architecture, data, and security sections of a Technical Design Authority submission and check their AI, hosting, code, API, and open-source choices against the MoJ's public guidance, and draft a runbook and an out-of-hours support plan before go-live (unofficial and off until enabled, not made or endorsed by the MoJ, and Claude Code is not on the MoJ's approved AI tools list), then v6.27.1 and v6.27.0 (both 2026-12-11): v6.27.1 makes Home Office and Defra assessments give the same answer when a document and the code disagree (the code deciding and the assessment saying what each one shows, where before the same evidence could be marked Not met in one run and Partly met in the next) and Defra assessments no longer give credit for evidence they could not see, on top of v6.27.0 (two experimental overlay packs, both off until enabled: `arckit-uk-homeoffice` with seven commands built from the Home Office's public engineering standards and `arckit-uk-defra` with eight built from Defra's public AI toolkit and architecture guardrails, neither made or endorsed by its department; design reviews recording their verdict and conditions in a fixed format `/arckit:health` reports open conditions from; searches and checks covering every folder documents are saved to with two vendors' reviews of the same file name both read; the project list returning after Claude Code compacts the conversation; and documents made from your own `/arckit:template-builder` templates savable), then v6.26.2 and v6.26.3 (2026-12-05 and 07): v6.26.3 keeps a `/arckit:pages` site to its own repository's documents, since a crafted link could show Markdown from any public GitHub repository under the site's address (GHSA-6pph-5c7w-5p58; an existing site is fixed by running `/arckit:pages` again), installs and updates the ArcKit CLI with uv only because the `arckit-cli` package on PyPI is not published by ArcKit, adds the Paperclip connector step to its plugin install, and explains the Document Map in the pages guide, and v6.26.2 has `/arckit:health` report unmet design-review conditions and stop flagging retired documents, adds a security policy, the square Antigravity icon, and the NL overlay's NORA and GEMMA commands handling a failed reference refresh the same way every time, on top of v6.26.1 (2026-12-01): hook and write-check fixes for the Antigravity plugin (tool names listed as both the CLI and the IDE know them, PreToolUse denials through `hookSpecificOutput.permissionDecision`, injected context kept under Claude Code's 10,000-character cap, and write checks on the CLI's `write_file` and `edit_file`), G-Cloud files migrated into `procurement/`, plainer CLI errors, and the repository's plan documents brought up to date (the Foundation certification opening January 2027, the practitioner pilot moved to 2027, and the first two named adopters listed in ADOPTERS.md, both supplier or consultancy firms), on top of v6.26.0 (2026-11-24): record sheets, allergen information, a cleaning schedule, and suppliers and contacts as day-to-day documents with their worksheets, `status --json` giving each list document's counts, and the Antigravity plugin given subagents, write checks, and a rule and published to its own repository, on top of v6.25.0 (2026-11-22), which added an experimental Google Antigravity plugin that passes Antigravity's own validator, on top of v6.24.0 (2026-11-20), whose closed questions a command asks in plain text now route through Claude Code's question selector one question at a time, on top of v6.23.0 (2026-11-19), which registered a new overlay pack carrying eight document types with generated answer worksheets, a print-limits table, and transcribed source pages, v6.22.1 (2026-11-17), which fixed section links that reopened or refused to scroll and added a Claude Code plugin page to arckit.org, then v6.22.0 (2026-11-12): /arckit:research made pure research with decisions left to the Wardley and SoBC commands, G-Cloud prices read from supplier pricing documents with stale downloads and crashes fixed, and an ARD manifest published for arckit.org, on top of v6.21.0 (2026-11-09): fresh-eyes review steps for HLD and DLD reviews (reviewers start from their prompt alone, and the independent agents are told that no finding is a valid answer) with a neutral moderator settling differences between vendor scores, then v6.20.0 (2026-11-07): writes stop when a gate cannot run instead of proceeding unverified, supplier bids are kept out of the context that scores them and supplier designs are read as evidence in HLD and DLD reviews, evaluate and score record integrity findings, an arc42 documentation overlay and the Dutch NORA and GEMMA commands joined the catalog, and the wheel and sdist now declare MIT AND CC-BY-SA-4.0, then v6.19.0 (2026-11-02), which distinguished scored and indicative chart marks with uncertainty envelopes for incomplete scores, landed a draft legacy IT assessment workflow, and rebuilt the SBOM command on SLSA v1.2 Build L0-L3 and Source L1-L4 and on OMB M-26-05 with dead FedRAMP and OMB links replaced, then v6.18.3 (2026-10-26), which turned the certification program from design into shipping (Open Badges 3.0 credentials signed RS256 behind a Worker API, an Awareness quiz and credential pages on arckit.org) and moved ArcKit FDE onto arckit.org at /fde/.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=tractorjuice/arc-kit&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=tractorjuice/arc-kit&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=tractorjuice/arc-kit&type=date&legend=top-left" />
</picture>

**The community footprint is silent: Hacker News holds one 1-point self-submission under its own name (May 2026) and no thread, so the stars ride practitioner word of mouth (the README's UK-government framing) rather than public debate.**
The provenance notes are unusually candid about model behavior, recording exactly which Claude Code versions changed how effort levels execute.

## Strengths

- The command surface is governance-specific and complete: the lifecycle from strategy to assurance exists as invocable commands, not advice documents.
- Provenance and citation discipline: artifacts record the model and effort that produced them, and external documents are cited inline with source quotes.
- Multi-harness distribution that ships: seven agent formats from one catalog, with per-format quirks documented (Copilot's 165 prompt files, Kimi's manifest-loaded skill).
- Human review is structural, not aspirational: the README states artifacts are drafts for qualified people to review, never advice.
- The overlay system composes jurisdictions and sectors without forking the core.

## Cautions

- Effectively one maintainer: 95 of the last 100 commits are the founder, so the bus factor is one person plus the community overlay authors.
- The license is mixed: MIT except the UK G-Cloud supplier overlay, which is public but proprietary and Claude-only, and the adapted arc42 template and Q42-derived quality material are CC BY-SA 4.0, so the full catalog is not open everywhere and the templates carry a share-alike term.
- Deep Claude Code favoritism: the premier experience (research agents, hooks, bundled MCP servers) degrades to plain command files elsewhere.
- Zero independent footprint means no field reports outside the README's own claims, and the governance domain (Orange Book, Green Book, ServiceNow) is exactly where silent errors are expensive.
- The breadth (76 commands across two domains) invites drift between overlays and core; the compatibility marketplace already exists because it happened once.

## Pricing

Free and open source under MIT (Copyright 2025 Mark Craddock, the LICENSE file's grant), with one exception: the `arckit-uk-gcloud` supplier overlay is public but proprietary and distributed only for Claude Code.
The same LICENSE file licenses the adapted arc42 template and Q42-derived quality material under CC BY-SA 4.0, and its added notices are why GitHub asserts no license for the repository.
No hosted tier and no paid plan anywhere in the project.

## Compared to

- [AI-DLC](../ai-dlc/index.md): AWS's harness-neutral lifecycle engine specs the software build; Arc Kit specs the architecture governance around it, with public-sector documents AI-DLC does not model.
- [Superpowers](../superpowers/index.md): the mandatory-workflow skill suite at 300x the adoption; Superpowers is general engineering discipline, Arc Kit is a governance domain catalog.
- [GitHub Spec Kit](../spec-kit/index.md): the spec-first movement's process layer; pair it with Arc Kit when the specs need business cases and design reviews attached.

## Bottom line

**Recommended for enterprise and public-sector architects who want their governance lifecycle as commands inside Claude Code, with provenance and citations attached to every artifact.**
Not for pure software spec work (Spec Kit and peers are lighter), multi-maintainer shops needing license uniformity, or teams off the Claude Code premiere who need the full research-agent experience.

## Changes

- 2026-10-13 - Created.
- 2026-10-14 - Added the release train (v6.18.0 through v6.18.2, October 10 to 12) and refreshed counts.
- 2026-10-25 - Rotation re-verification of every cited source (all alive, the release train unchanged at v6.18.2): recorded the overlay catalog's growth to fourteen community plugins (France, Netherlands, Austria, Canada, Australia, and USA among the newer jurisdictions), the standalone arckit-claude marketplace as the recommended Claude Code install, and the Open Badges certification program.
- 2026-10-26 - Corrected the star-history chart light-source markup (the light source carried the dark-theme parameter; it now points at the default chart).
- 2026-10-27 - Recorded the v6.18.3 release (2026-10-26: the certification stack shipped, Open Badges 3.0 credentials signed RS256 with a Worker API and an Awareness quiz on arckit.org, plus ArcKit FDE hosted at /fde/).
- 2026-11-07 - Recorded the v6.19.0 release (2026-11-02: scored versus indicative chart marks with uncertainty envelopes, a draft legacy IT assessment workflow, and the SBOM command rebuilt on SLSA v1.2 and OMB M-26-05) and refreshed the status date.
- 2026-11-08 - Recorded the v6.20.0 release (2026-11-07: fail-closed gates that stop a write when the gate cannot run, supplier bids isolated from the context that scores them with supplier designs read as review evidence, integrity findings recorded by evaluate and score, the arc42 overlay and Dutch NORA and GEMMA commands, and MIT AND CC-BY-SA-4.0 declared for the packages).
- 2026-11-12 - Recorded the v6.21.0 release (2026-11-09: fresh-eyes HLD and DLD review steps whose reviewers start from their prompt alone, independent agents told that no finding is a valid answer, and a neutral moderator settling differences between vendor scores) and refreshed the status date.
- 2026-11-13 - Recorded the v6.22.0 release (2026-11-12: /arckit:research made pure research with decisions left to Wardley and the SoBC, G-Cloud prices read from supplier pricing documents with stale downloads and crashes fixed, and an ARD manifest published for arckit.org) and refreshed the status date.
- 2026-11-21 - Recorded the v6.22.1 through v6.24.0 releases (2026-11-17 to 20: section-link fixes and a Claude Code plugin page on arckit.org, a new overlay pack with eight document types, generated answer worksheets, and a print-limits table, and closed questions routed through Claude Code's question selector one at a time), moved the community-plugin count to nineteen (Netherlands, UK legacy-IT and food-sector, agent-architecture, O-AA, arc42, and repo packs among the newer), and refreshed the status date.
- 2026-11-25 - Recorded the v6.25.0 and v6.26.0 releases (2026-11-22 and 24: an experimental Google Antigravity plugin, then record sheets, allergen information, cleaning schedule, and suppliers and contacts documents with their worksheets, `status --json` list-document counts, and the Antigravity plugin given subagents, write checks, and a rule and published to its own repository) and refreshed the status date.
- 2026-12-02 - Rotation re-verification of every cited source (all alive): recorded the v6.26.1 release (2026-12-01: Antigravity plugin hook and write-check fixes, G-Cloud files moved into procurement/, and plan documents naming the Foundation certification for January 2027, the practitioner pilot for 2027, and the first two named adopters), moved the plugin count to the README's twenty optional plugins, settled the preflight license finding against the LICENSE file (MIT with the proprietary overlay carve-out and CC BY-SA 4.0 on the arc42 and Q42 material), and corrected the Hacker News footprint from zero to one 1-point self-submission.
- 2026-12-04 - Rotation re-verification of every cited source (all alive): the release train stands at v6.26.1 with the default branch's post-release merges recorded (upkeep checks leaving retired documents out, a square Antigravity icon, and docs merges), the README still counting 76 core commands and 20 optional plugins, the LICENSE terms unchanged, and the 95-of-100 commit share and the one 1-point Hacker News self-submission holding; meaning otherwise unchanged.
- 2026-12-08 - Recorded the v6.26.2 and v6.26.3 releases (2026-12-05 and 07: health reporting unmet design-review conditions and no longer flagging retired documents, a security policy, then the `/arckit:pages` fix that keeps a site to its own repository's documents under GHSA-6pph-5c7w-5p58, a uv-only CLI install since the `arckit-cli` package on PyPI is someone else's copy, the Paperclip connector step, and the Document Map guide), with the default branch at the v6.26.3 release commit.
- 2026-12-11 - Rotation re-verification of every cited source (all alive: both chart URLs live on solo retry, the README read through its raw file after the blob answered 429, the LICENSE file's terms unchanged, and the footprint check re-run with the same single 1-point self-submission): the release train stands at v6.26.3 with the default branch carrying post-release docs merges (the fixed 32K output-limit warnings replaced with the limit's actual cause, #1214, and review-record follow-ups, #1226), the README still counting 76 core commands and 20 optional plugins, and the 95-of-100 commit share holding; meaning otherwise unchanged.
- 2026-12-12 - Recorded the v6.27.0 and v6.27.1 releases (both 2026-12-11: the experimental UK Home Office and Defra overlay packs, fixed-format design-review verdicts `/arckit:health` reports open conditions from, and wider document discovery, then the evidence-conflict fixes that let the code decide when a document and the code disagree), with the default branch at the v6.27.1 release commit.

- 2026-12-14 - Volatile refresh: pushed 2026-12-14 with the default branch carrying the merged UK Ministry of Justice overlay (principles, TDA, AI governance, hosting), repository options kept when a value is blank or changed outside git, and SECD-MOD and PRIN-COMP reference links pointing at the named documents, no new release.
- 2026-12-15 - Recorded the v6.28.0 release (2026-12-14: nine experimental commands in the optional arckit-uk-moj overlay for Ministry of Justice Technical Design Authority submissions, drafting a runbook and an out-of-hours support plan) and refreshed the status date (default branch last committing 2026-12-15 with the Mermaid 12.4.1 update).
- 2026-12-16 - Volatile refresh: pushed 2026-12-16 with the default branch carrying the /arckit:pages fixes (only this run's hook output counting in Pages, and the site saying when it has not built the site and why), no new release.
- 2026-12-19 - Volatile refresh: pushed_at 2026-12-18 from a side-branch push with main still at the 12-16 pages fixes, no new release.

## See also

- [Spec Driven Development Feature Matrix](../spec-driven-development-feature-matrix/index.md) - the category comparison this note joins
- [AI-DLC](../ai-dlc/index.md) - the lifecycle-engine neighbor on the software side of the category
- [Superpowers](../superpowers/index.md) - the general workflow suite at the category's largest adoption
- [GitHub Spec Kit](../spec-kit/index.md) - the spec-first process layer Arc Kit's artifacts would feed
- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the tracker this section extends

## References

- https://github.com/tractorjuice/arc-kit - repository, counts, mixed-license note, the 76-command catalog, and provenance notes as of 2026-10-13
- https://arckit.org/ - the project site and governance-workflow framing
- https://github.com/tractorjuice/arc-kit/blob/main/README.md - the install formats (Claude Code, Gemini, Copilot, Mistral, Kimi, Codex, OpenCode), the plugin marketplace composition, and the drafts-for-review disclaimer
- https://github.com/tractorjuice/arc-kit/blob/main/LICENSE - the MIT grant (Copyright 2025 Mark Craddock), its carve-out for the proprietary arckit-uk-gcloud overlay, and the CC BY-SA 4.0 term on the arc42 template and Q42 quality material, read 2026-12-11 <!-- preflight-license: unknown -->
- https://hn.algolia.com/api/v1/search?query=ArcKit%20Agentic%20AI%20Architecture%20Government&tags=story - the footprint check, 2026-12-11: one 1-point self-submission (the maintainer's May 2026 post on ArcKit as the agentic AI architecture governance for governments) and no thread
