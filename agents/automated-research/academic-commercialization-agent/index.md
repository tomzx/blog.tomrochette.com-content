---
title: Academic Commercialization Assessment Agent
created: 2026-12-01
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, automated-research, deep-research, evidence-grounding]
readability: 3
audience_notes: >
  Engineers building multi-agent research pipelines who want an evidence-registry design where code freezes the sources before any model reasons, and technology-transfer staff evaluating triage tools.
  Assumes you know what a retrieval-backed report is and why a model-computed score is a problem.
---

Academic Commercialization Assessment Agent is Jason Chai's MIT-licensed CrewAI and FastAPI pipeline that turns a research paper or topic into a cited commercialization readiness report, with technology, manufacturing, patent, and market scores computed by code over a frozen source registry.

**It is the category's clearest example of evidence-first orchestration: deterministic code retrieves, validates, and freezes every source before six AI agents assess that registry, and the weighted total is recomputed by code rather than taken from the model.**

## What it is

You submit a topic or a paper PDF, pick a report language and a scoring profile, and the pipeline retrieves academic, patent, and market sources, validates them, freezes them into a registry, and then runs three parallel evidence nodes (academic, patent, and market analysis) into a sequential writer, reviewer, and scorer.
The stack is CrewAI for the agent stages and FastAPI for the server, with a browser, CLI, and resume surface, and an interrupted run resumes from the last verified checkpoint as a new linked run rather than overwriting the original.
The repository is shuxiachai/academic-commercialization-agent, created 2026-06-25, MIT with a LICENSE file naming Jason Chai, and the author runs a hosted workbench at academic-agent.cc beside a local quick start.
The stated audience is technology transfer offices, founders, and investors, and the reports are decision support for research triage, not legal, regulatory, technical, or investment advice.

## Status

**Active.**
Pushed 2027-01-01, with pull requests still landing, the latest #1877.
Latest release v2.2.0, published 2026-12-28.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=shuxiachai/academic-commercialization-agent&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=shuxiachai/academic-commercialization-agent&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=shuxiachai/academic-commercialization-agent&type=date&legend=top-left" />
</picture>

## Strengths

- Evidence first, model second: code retrieves and freezes the sources, each LLM stage sees only the registry, and a Sources view browses the saved text behind a citation ID with no model call.
- The weighted score is computed by code, so the model cannot argue its way to a number.
- Measured in the open: protocols, held-out checks, and errata live in the repository, including the four-agent variant that used 54.89% fewer median tokens than the six-agent default.
- Sample reports are readable without an account or keys, labelled as historical output from an earlier pipeline version.

## Cautions

- The scores are not validated against outcomes: the held-out cohort compressed TRL toward 7, and the README itself warns that a valid citation ID does not mean the source supports the claim.
- Autonomy is deliberately limited, which is the design, but it makes the tool a triage pass rather than diligence.
- You bring your own LLM key and a Tavily or Serper search key, and the runs are billed to those providers.
- One author holds almost all the commits, and the zero Hacker News footprint means no independent evaluation has surfaced.
- The surface is wide for one maintainer: web, CLI, API, PDF export, paid-request receipts, and a Chinese README.

## Pricing

Free and MIT; the hosted workbench needs a free account on top of your own LLM and search keys, so pricing does not apply beyond your provider usage.

## Compared to

- [GPT Researcher](../gpt-researcher/index.md): a general question-to-report researcher; choose it when the question is open, and this tool when the question is whether a technology is worth licensing.
- [Local Deep Research](../local-deep-research/index.md): the local-first researcher; choose it when the material cannot leave your machine.
- [data-to-paper](../data-to-paper/index.md): the reverse direction, data to a manuscript; this tool reads a finished paper and asks about its market.

## Bottom line

**Recommended for technology-transfer and R&D staff who want a cited first-pass triage they can audit line by line. Not for anyone who needs diligence, or a score they can take to an investment committee.**

## Changes

- 2026-12-01 - Created.
- 2026-12-03 - Volatile re-verification: recorded the thirteen December 3 merges (keyboard focus and web-report rendering fixes, claim-workflow gap closures, and the newcomer claim rules), with v2.1.0 still the latest release.
- 2026-12-05 - Volatile re-verification: recorded the thirty commits from the afternoon of December 3 to the morning of December 5 (CLI input validation, the December 4 accessibility batch of thirteen pull requests, and the December 5 right-to-left reports and admin-console fixes), with v2.1.0 still the latest release.
- 2026-12-07 - Volatile re-verification: recorded the twenty-six commits from 13:47 UTC December 5 to the morning of December 7 (web-report rendering and bare-address links, browser journeys for account settings, start, and verification, screen-reader stage announcements and sidebar-toggle state, timed-out run-result reads, and the unquoted-topic CLI refusal), with v2.1.0 still the latest release.
- 2026-12-07 - Rotation re-verification: every cited URL re-fetched and live, the contributor concentration re-read (the lead author at 1,355 commits and the next four between 10 and 44, against 1,349 and 10 to 31 on December 1), and the Hacker News footprint re-read at zero stories.
- 2026-12-09 - Volatile re-verification: recorded the thirty-four commits from the afternoon of December 7 to the morning of December 9 (deadline and race fixes on account, sign-out, and admin paths, refusal localization via X-Error-Code, the OpenAPI refusal listing, citation-check unit reading, the `--topic` input refusal, toast visibility, the zh-CN sample page and the Chinese Sources strings, the papers browser journey, scorecard finding numbers resolved to source IDs, the English-only report-scope audit note, and the resume output-limit warning), with v2.1.0 still the latest release and the push date moved to December 9.
- 2026-12-10 - Volatile re-verification: recorded the eight commits from the afternoon of December 9 to the early hours of December 10 (run-tab history, the key form opening at the model field, the words-only NO_GO display, five-point-scale score tiers in scorecard reasons, the English Sources rewording, report-language marks on scorecard explanations and Compare lines, the delayed in-flight waiting note, and receipt rewording), with v2.1.0 still the latest release and the push date moved to December 10.
- 2026-12-11 - Volatile re-verification: recorded the seventeen commits from the morning of December 10 to the morning of December 11 (the Model Studio naming and output-room pair, the search preview and usage-line notes, the keyboard focus and cancellation work, the composer limit and run-search announcements, the feedback timeout, the ops-report refusal, the verdict-gloss fix, and the good-first-issue gate), the push date moved to December 11, v2.1.0 still the latest release.
- 2026-12-14 - Volatile re-verification: recorded the December 14 batch of twelve commits (the source-link parameter stripping, the sign-in and access-code announcements, the evidence-limitation quoting, the ETA bounding, the market-cap and publisher-name wordings, the Scorecard retry, the Japanese patent era letters, the language-copy deduplication, the word-multiplier read, the Chinese scope-card join, and the reference-list ellipsis), the push date moved to December 14, v2.1.0 still the latest release.
- 2026-12-15 - Volatile re-verification: the December 15 batch recorded (verdict quoting across every form and Compare, the automated-check lead split, the usage-fold caveat, the locale-colon label, and punctuation recognition in market estimate titles), the push date moved to December 15.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live, with the push still at December 15 and v2.1.0 still the latest release, the Hacker News footprint re-read at zero stories, and the contributor concentration re-read at 30 contributors with the lead at 1,357 commits and the next four between 16 and 50 (against 1,355 and 10 to 44 on December 7).
- 2026-12-19 - Volatile re-verification: the December 18-19 batch recorded (ten commits, newest 01:39 UTC December 19: the three-language route and label localization, the Semantic Scholar retry, the Korean and German decision-brief reads, the citation-check concentration units, and the ClinicalTrials.gov naming), and the push date moved to December 19.
- 2026-12-20 - Volatile re-verification: recorded the December 19 daytime and December 20 batch (Portuguese report conclusions and decision-brief routes read in the report's language, the title-gate bigram fix, the localized checks panel and reference legend, the tesla, peak-watts, and multi-unit citation-check reads, and the Korean and German display localization, beside the December 20 fixes: declining routes shown with restated criteria skipped, metric thresholds and versus-prose and FPS units handled in the citation check, manner terms excluded from the patent title gate, writer notes trimmed before the report title, and the paper smoke's file chooser), the push date moved to December 20, v2.1.0 still the latest release.
- 2026-12-22 - Volatile re-verification: recorded the December 21-22 batch (the regulator-search and EMA-before-FDA source fixes, the five-and-three reviewed merges #1195 and #1196, the PDF display mark at v13, and the claims-CI stall closer #1198), the push date moved to December 22, v2.1.0 still the latest release.
- 2026-12-23 - Volatile re-verification: recorded the December 23 morning merge (#1203) landing reviewed pull requests #1199 to #1202 onto main, its commits naming the unreadable-unit abstain in grounding, the topic-alias market relevance filter, and the Google Patents publisher name.
- 2026-12-25 - Volatile re-verification: recorded the December 24-25 batches (the score line reading technology rather than asset #1290, the reviewed merges #1295 and #1299 to #1302, the start page's six-AI-agents self-description replacing the six-stage workflow wording #1310, the reviewed merges #1306 to #1308 beside the issue dedup, and the attached-paper readout and phone fixes), the self-description change folded into the note's orchestration line, the push date moved to December 25, v2.1.0 still the latest release.
- 2026-12-26 - Volatile re-verification: recorded the December 26 batch (Arabic and Hindi print support #1366, the shared report's closable sign-in notice #1371, the run-header scroll fix, the cross-model resume expectation, the reviewed merges #1373 and #1374 beside #1305, and the resume-note redraw on late facts #1372), v2.1.0 still the latest release.
- 2026-12-27 - Volatile re-verification: recorded the December 27 batch (the verified email address change #1438 with its confirmation #1432, and the five reviewed merges #1425, #1427, #1428, #1430, #1431, and #1433 landing as #1435), v2.1.0 still the latest release.
- 2026-12-28 - Volatile re-verification: recorded the December 28 batch (sequential patent-page reads that stop when the site refuses, with the unread pages named on the Sources page and in the references #1508 and #1509, the Chinese condition read after the verdict #1506, and guessed types and years shown as such with unknown options refused and sign-in, offline, and citation checks fixed #1505, beside the reviewed merges #1498 to #1504), with v2.1.0 still the latest release.
- 2026-12-29 - Volatile re-verification: recorded the v2.2.0 release (published 11:45 UTC December 28 after the prior run's fetch, its notes collecting ten weeks since v2.1.0 with email accounts, pre-spend topic reads, conclusion opening, wider citation-check number reading, and 469 of 763 merged pull requests from outside contributors) and the December 28-29 batch (a capped hundred-commit fetch, newest 07:53 UTC December 29: compare ranges in words #1616, refused answers and case-sensitive units #1615, singular counts #1610, thinking-token room for Claude helper calls #1608, review-rejection reasons and cross-scale figures #1605, power-of-ten unit scales #1604, wrapped correction plans #1602), the release train in the status line moved to v2.2.0 the latest.
- 2026-12-30 - Volatile re-verification: recorded the December 30 batch (provider balance, server, and content-check failures recognized as named causes, ended-session refusals for run mutations and paid requests fixed, and the current suite size and coverage reported in both READMEs, through the reviewed merges #1671 to #1675), and the push date moved to December 30, with v2.2.0 still the latest release.
- 2027-01-01 - Volatile re-verification: recorded the December 31 and January 1 batches (the opt-in programmatic access tokens #1766, the local read-only MCP server #1788, /llms.txt #1763, the home-page topic ask #1857, and the Korean-label, Traditional-Chinese, verdict-conclusion, DOI-topic, and citation-figure fixes through #1877), with v2.2.0 still the latest release and the push date moved to January 1.

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [GPT Researcher](../gpt-researcher/index.md) - the general-purpose deep researcher this tool's evidence registry narrows
- [Local Deep Research](../local-deep-research/index.md) - the local-first alternative when the paper cannot leave the machine
- [data-to-paper](../data-to-paper/index.md) - the opposite pipeline, from data to a manuscript
- [Automated research](../_index.md) - the category index

## References

- https://github.com/shuxiachai/academic-commercialization-agent - created 2026-06-25, MIT, default branch main (fetched 200, 2026-12-01)
- https://api.github.com/repos/shuxiachai/academic-commercialization-agent/readme - the README: pipeline design, try-it table, sample reports, measured results, and limitations (fetched 200, 2026-12-01)
- https://api.github.com/repos/shuxiachai/academic-commercialization-agent/releases/tags/v2.1.0 - the v2.1.0 notes: keyless samples and the market-score disclosure (fetched 200, 2026-12-01)
- https://api.github.com/repos/shuxiachai/academic-commercialization-agent/contents/LICENSE - the MIT license text, Copyright 2026 Jason Chai (fetched 200, 2026-12-01)
- https://api.github.com/repos/shuxiachai/academic-commercialization-agent/contributors - the contributor concentration behind the one-author caution (fetched 200, 2026-12-01)
- https://academic-agent.cc - the hosted workbench: free account, own LLM and search keys, six agents, cited reports (fetched 200, 2026-12-01)
- https://academic-agent.cc/samples - the sample reports readable without an account or keys (fetched 200, 2026-12-01)
- https://hn.algolia.com/api/v1/search?query=%22academic%20commercialization%22&tags=story - the zero-story Hacker News footprint behind the zero-discussion caution (fetched 200, 2026-12-01)
