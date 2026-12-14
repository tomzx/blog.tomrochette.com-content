---
title: Academic Commercialization Assessment Agent
created: 2026-12-01
updated: 2026-12-14
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, automated-research, deep-research, evidence-grounding]
readability: 3
audience_notes: >
  Engineers building multi-agent research pipelines who want an evidence-registry design where code freezes the sources before any model reasons, and technology-transfer staff evaluating triage tools.
  Assumes you know what a retrieval-backed report is and why a model-computed score is a problem.
---

Academic Commercialization Assessment Agent is Jason Chai's MIT-licensed CrewAI and FastAPI pipeline that turns a research paper or topic into a cited commercialization readiness report, with technology, manufacturing, patent, and market scores computed by code over a frozen source registry.

**It is the category's clearest example of evidence-first orchestration: deterministic code retrieves, validates, and freezes every source before six LLM stages reason over that registry, and the weighted total is recomputed by code rather than taken from the model.**

## What it is

You submit a topic or a paper PDF, pick a report language and a scoring profile, and the pipeline retrieves academic, patent, and market sources, validates them, freezes them into a registry, and then runs three parallel evidence nodes (academic, patent, and market analysis) into a sequential writer, reviewer, and scorer.
The stack is CrewAI for the agent stages and FastAPI for the server, with a browser, CLI, and resume surface, and an interrupted run resumes from the last verified checkpoint as a new linked run rather than overwriting the original.
The repository is shuxiachai/academic-commercialization-agent, created 2026-06-25, MIT with a LICENSE file naming Jason Chai, and the author runs a hosted workbench at academic-agent.cc beside a local quick start.
The stated audience is technology transfer offices, founders, and investors, and the reports are decision support for research triage, not legal, regulatory, technical, or investment advice.

## Status

Active: 813 stars and 129 forks as of 2026-12-01, last pushed 2026-12-14 with the December 14 batch first (source links dropping jsessionid and PATENTSCOPE's _cid, #1042, screen readers told of sign-in and access-code errors, #1008, the report's evidence limitations quoted when they are written as paragraphs, #1020, ETA ranges bounded by contributing runs, #1019, the market-cap note worded plainly in each language's punctuation, #1021, a failed Scorecard read made retryable, #1017, Japanese patent numbers read with an H or S era letter, #1018, a page and its language copy read as one market source, #1011, word multipliers read as the number stated, #1016, the Chinese scope card's sentences joined without a space, #1007, a cut title's ellipsis kept in the reference list with Individual inventor written in Chinese, #1000, and a market site's publisher named from its title, #1001), then the December 11 afternoon and December 12 batch (the composer saying it has no helper calls so far while a run is going, #942, funding rounds left out of the scorecard's market-size figures, #957, the FAQ's Chinese wording naming plainly which runs its three a day applies to, #958, a run's topic kept when its worker stopped before writing its status, #960, the usage tooltip reworded to walk through steps by stage without the false partial and in-flight labels, and the filelock 4.3.0 bump closing thirty advisories published on December 5, #963, beside the setup-uv action bump, #900), then thirty commits landing from the afternoon of December 3 to the morning of December 5 and twenty-six more from 13:47 UTC December 5 to the morning of December 7 (the December 5-7 follow-ups first: printouts carrying the assessment date, reports and drafts opened at the section their fragment names, the collapsed sidebar restored on a widened page, and Enter confirming IME text in the topic field, #753, #752, #755, and #754; web reports rendering horizontal rules and block quotes and linking bare web addresses, #800 and #810; browser journeys for account settings and saved keys and for account start and verification, #797 and #802; screen readers told when a running run moves to its next stage and the sidebar toggle's expanded state exposed, #796 and #723; stalled run-result reads timed out, #801; requested PDFs kept across run navigation, #779; a compare fix that says neither scorecard was read only when true, #806; and a CLI refusing left-over words of an unquoted --topic, #804; then the December 3-5 work: the decision conclusion of the first deepseek report read once, start times on run rows sharing a topic, and link-checker option validation, pull requests 644, 675, and 669; unknown weight profiles and stagger values refused before a run or benchmark starts, 674 and 682; the December 4 accessibility batch, thirteen pull requests (661 and 681 to 713), raising small-text contrast to 4.5:1 in both themes, stopping looping animations under reduced motion, keeping score and run indicators visible in forced colors, applying the saved theme before first paint, enlarging interface text with the browser's font size setting, printing a run's whole report, adding a skip link and a contents list, laying out run topics in their own writing direction, and keeping Canadian dollars apart from US dollars in market figures; and the December 5 batch, eleven pull requests (708 to 744), laying out Arabic reports right to left, rejecting unknown language values and invalid dates, adding a browser journey comparing two runs, clearing passwords from the admin console, announcing report feedback status updates, and listing market figures written as $4.5B or $500M; and thirty-four more from the afternoon of December 7 to the morning of December 9 (the December 7 afternoon reliability batch first: account writes and sign-out requests given deadlines, upload and Start refusals localized via X-Error-Code, the admin funnel and action dialog races fixed, reset and verification links kept retryable, the sample reader's reads bounded at 15 seconds, the Compare picker closed on navigation, and the N shortcut made optional; then December 8: resume refusal messages localized, heading levels ordered, unanswered cancellation and deletion requests bounded, every API refusal listed in OpenAPI, the citation check reading weight, atomic, and volume percent as units, an empty or over-long `--topic` refused before a run, toasts kept visible with the quota reset named in the reader's clock, and sign-in ending announced; then the December 9 morning batch: the Chinese sample page served as zh-CN, the Chinese Sources strings reworded to name no field, run read failures localized, a browser journey for attaching, replacing, refusing, and removing papers, scorecard finding numbers resolved to source IDs, the sample named and linked under the landing page's scorecard, the report-scope audit documented as reading English reports only, file drops outside the composer prevented, a new-password refusal explained, a Resume warned when it would stop at the same output limit again, running state kept aligned with the committed terminal record, and exported PDFs keeping lists that follow a text line), and eight more from the afternoon of December 9 to the early hours of December 10 (an open run's tab kept in its history entry, a failed run's Change the model opening the key form at the model field, a lone NO_GO or CONDITIONAL_GO verdict shown in words with the contract's English glosses dropped, score tiers written into scorecard reasons on the five-point scale, the English Sources notes reworded to match the Chinese ones, scorecard explanations and Compare report lines marked with the report's language, the in-flight waiting note delayed, and receipt strings reworded), and seventeen more from the morning of December 10 to the morning of December 11 (the December 10 daytime batch first: a same-verdict bracketed gloss treated as bare in decision_verdict, #929, the ops report stopped when --root is not a folder, #928, Model Studio asked for enough output room to write a report, #926, the saved model field in API keys given a visible label, #931, a saved key's check naming Model Studio rather than Qwen, #932, the search preview's failure reason localized, #933, a run's usage line saying its search plan came from the preview, #930, keyboard focus kept across paper attach and remove and a refused resume, #935, good first issues left to contributors with fewer than seven merged pull requests, #938, worker endings explained in Technical details, #934, keyboard cancellation exercised in the Chromium smoke suite, #937, and sendFeedback requests bounded at a 15-second timeout, #847, then the December 11 morning batch: composer writers told when a field reaches or cuts at its limit, #927, run search results announced with queries folded like Compare, #936, cancellation confirmed before a run stops, #939, verdict labels joined with quotes by the interface's colon, #940, and run states told apart by more than colour, #941), after the thirteen merged changes of December 3 (pull requests 545, 582, 631, 642, 643, 654 to 657, 659, 662, 668, and 670) and the five of November 30 and December 1 (pull requests 628 through 641), and a release train at v1.0.0 (July 19), v2.0.0 (August 25), and v2.1.0 (October 17, 2026), the latest.
The community is one dominant author with helpers: shuxiachai holds 1,355 of the commits, four other contributors hold between 10 and 44 each (one of them the calude bot) as of 2026-12-07, and the README credits API costs to a sponsor (Infistar).
The footprint is thin for the star count: zero Hacker News stories on two Algolia searches (2026-12-01), and the web results beyond GitHub are directory listings (gitbuyer, SkillsLLM, and beam for AI, which records a single maintainer) and one Threads bookmark post.
The README's measured-results section is the project's own criticism: the first held-out cohort found TRL scores compressed toward 7, under-scoring mature technologies, and the v2.1.0 release notes answer it with a clearer disclosure of what the market score can and cannot show.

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

## See also

- [GPT Researcher](../gpt-researcher/index.md) - the general-purpose deep researcher this tool's evidence registry narrows
- [Local Deep Research](../local-deep-research/index.md) - the local-first alternative when the paper cannot leave the machine
- [data-to-paper](../data-to-paper/index.md) - the opposite pipeline, from data to a manuscript
- [Automated research](../_index.md) - the category index

## References

- https://api.github.com/repos/shuxiachai/academic-commercialization-agent/commits?since=2026-12-10T00:00:00Z&per_page=30 - the December 10 daytime and December 11 morning batches behind this refresh (fetched 200 through the authenticated API, 2026-12-11)

- https://github.com/shuxiachai/academic-commercialization-agent - repository: 813 stars, 129 forks, created 2026-06-25, pushed 2026-12-01, MIT, default branch main (fetched 200, 2026-12-01)
- https://api.github.com/repos/shuxiachai/academic-commercialization-agent/readme - the README: pipeline design, try-it table, sample reports, measured results, and limitations (fetched 200, 2026-12-01)
- https://api.github.com/repos/shuxiachai/academic-commercialization-agent/releases/tags/v2.1.0 - the v2.1.0 notes: keyless samples, paid-request receipts, tool calling, and the market-score disclosure (fetched 200, 2026-12-01)
- https://api.github.com/repos/shuxiachai/academic-commercialization-agent/contents/LICENSE - the MIT license text, Copyright 2026 Jason Chai (fetched 200, 2026-12-01)
- https://api.github.com/repos/shuxiachai/academic-commercialization-agent/contributors - the author concentration: shuxiachai at 1,355 commits, four other contributors between 10 and 44 (1,349 and 10 to 31 on 2026-12-01) (fetched 200, 2026-12-01 and 2026-12-07)
- https://api.github.com/repos/shuxiachai/academic-commercialization-agent/commits?since=2026-12-01T00:00:00Z&per_page=40 - the December 1-3 main commits behind the push-date and batch reading (fetched 200 through the authenticated API, 2026-12-03)
- https://api.github.com/repos/shuxiachai/academic-commercialization-agent/commits?since=2026-12-03T00:00:00Z&per_page=80 - the forty-four December 3-5 main commits, the thirty after the December 3 morning refresh behind the push-date and batch reading, newest 09:14 UTC December 5 (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/shuxiachai/academic-commercialization-agent/commits?since=2026-12-07T12:00:00Z&per_page=100 - the thirty-four December 7-9 main commits behind the 2026-12-09 batch reading, newest 06:59 UTC December 9 (fetched 200 through the GitHub API, 2026-12-09)
- https://academic-agent.cc - the hosted workbench: free account, own LLM and search keys, six agents, cited reports (fetched 200, 2026-12-01)
- https://academic-agent.cc/samples - the sample reports readable without an account or keys (fetched 200, 2026-12-01)
- https://hn.algolia.com/api/v1/search?query=%22academic%20commercialization%22&tags=story - the zero-story Hacker News footprint, zero stories again on 2026-12-07 (fetched 200, 2026-12-01 and 2026-12-07)
- https://www.beamforai.com/tools/shuxiachai/academic-commercialization-agent - the directory listing recording a single maintainer and a new velocity class (fetched 200, 2026-12-01; fetched 200 again on 2026-12-07, when the served HTML carried no maintainer text)
