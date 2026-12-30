---
title: Verbatim Citation Gate
created: 2026-10-10
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, evaluation-review, citations, hallucination, guardrails, rag]
readability: 3
audience_notes: >
  Engineers building RAG or research agents whose failure mode is fabricated quotes, and who want a gate that costs no tokens.
  Assumes you know what grounded citation checking tries to do and what an LLM judge is.
---

Verbatim Citation Gate is an MIT two-stage citation auditor that catches fabricated RAG quotes deterministically before any model call, then hands only quotes that actually exist to a skeptical LLM judge.

**The mechanism is the order of the checks: a zero-dependency, zero-token verbatim gate rejects fabricated, stitched ("frankenquote"), and misattributed quotes for free, so the expensive judge only ever sees quotes the sources contain, and the judge itself starts at "unsupported" and fails closed when its output does not parse.**

## What it is

A pip-installable Python package (on PyPI as verbatim-citation-gate since 2026-11-16, after a git-URL-only start) with stage one in `gate.py`: pure `re` plus substring matching over a normalized form (case, smart quotes, dashes, and whitespace folded, numbers and percent preserved), returning `not_found` or `misattributed` with no network and no model.
Stage two in `judge.py` takes any `(system, user) -> str` callable, so it wires to Claude, GPT, Gemini, Mistral, Cohere, or a local Qwen without adapters, and returns `supports`, `partial`, `unrelated`, or `contradicts`.
The judge's prompt encodes three rules: default-refute (the verdict starts at unsupported and ties break against the claim), outside knowledge is inadmissible (a claim can be true and still unsupported by this source), and full-strength support or the verdict caps at `partial`.
Each named failure mode has its own test, including `test_audit_fabrication_never_calls_judge`, which proves a fabricated quote costs zero model calls.
The docs page describes the maintainer as the Palo Alto AI Research Lab, a self-styled name; the repository itself belonged to a personal GitHub account (tonydzi), and no GitHub organization of that lab name exists as of 2026-10-11.

## Status

Dormant, restored: the whole tonydzi GitHub account vanished as of 2026-12-23 (user, repository, releases, and docs page all 404), four days after the 2026-12-19 rotation had re-fetched every one of them live, and was back by 2026-12-29 with every artifact intact, the user record keeping its original 2025-01-14 creation date, all eight releases from v0.1.0 (2026-08-04) to v0.3.5 (2026-12-12) answering again, and the docs page serving its title.
The restoration added one commit the pre-outage runs never saw: the default branch's head is a 2026-12-22 docs commit correcting statements the code does not support, which landed after the 2026-12-19 rotation and which the 2026-12-23 death check missed, and the repository-level pushed date now reads 2026-12-22 before the default branch moved again on 2026-12-30, merging an outside contribution (PR 25) that enforces minimum evidence for normalized quote matches.
The project stays dormant: v0.3.5 (2026-12-12) is still the newest release, the PyPI registry still carries exactly the four versions 0.3.2 through 0.3.5 with its project URLs pointing at the repository, issue tracker, and docs page (all live again), and the HN search still returns zero threads as of 2026-12-29, so the outside picture is unchanged: a solo mechanism whose outside contributions (PRs 12, 18, 19, 20, 22, 23, 24, and 25) all landed in its last two months.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=tonydzi/verbatim-citation-gate&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=tonydzi/verbatim-citation-gate&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=tonydzi/verbatim-citation-gate&type=date&legend=top-left" />
</picture>

## Strengths

- The free first stage is an effective filter: three quote-failure classes (fabricated, frankenquote, misattributed) each get a named test, and the contiguous-match design is what makes stitched quotes fail.
- Fail-closed judge: an unparseable judge response never counts as support, which is the right default for a verification component.
- The smallest possible judge contract (`(system, user) -> str`) means the gate outlives any vendor SDK.
- Misattribution is surfaced as its own verdict rather than collapsed into not-found, because the two failures need different fixes upstream.

## Cautions

- Dormant upstream with a disrupted history: the tonydzi account disappeared for roughly six days (observed gone 2026-12-23, restored by 2026-12-29) and its last activity is a 2026-12-22 docs commit correcting statements the code does not support, so check its docs claims against the tests rather than the prose.
- Near-zero adoption: 4 stars and zero discussion as of 2026-10-11, with the October v0.3.0 contribution the only outside involvement on record at that date, so treat it as a promising pattern to copy, not a dependency to trust.
- Exact-verbatim matching misses legitimate paraphrase and cross-sentence citations by design, so it fits quote-style citation systems only.
- The distribution moved from a git-URL install to PyPI in November 2026 (0.3.2 through 0.3.5 published there by 2026-12-12), and the release train ran twice in August, paused, then resumed in October and stayed roughly monthly until the account's deletion briefly ended it (restored 2026-12-29, no release since v0.3.5).
- The "Palo Alto AI Research Lab" branding on the docs was uncorroborated by any organization, funding, or publication record a reader could check.

## Pricing

Does not apply: MIT-licensed, free, stage one costs zero tokens and stage two costs whatever model you attach.

## Compared to

- [deepeval](../deepeval/index.md): its faithfulness metrics judge grounding with an LLM on every check; choose Verbatim Citation Gate to make the deterministic substring check absorb the obvious fabrications first, and keep deepeval for everything non-verbatim.
- [Jevals](../jevals/index.md): typed decision-model judges that calibrate per question; Jevals is the general judge layer, this gate is the free pre-filter that shrinks what any judge sees.
- [Phoenix](../phoenix/index.md): RAG evals and tracing at platform scale; run the platform for visibility and bolt this gate onto the citation path where fabrication actually hurts.

## Bottom line

**Recommended as a pattern and a small library for quote-citing pipelines: adopt the two-stage order (deterministic verbatim check, then skeptical judge) even if you reimplement it.**
Not for paraphrase-tolerant citation systems; the upstream went dark for six days in December 2026 and is dormant again as of 2026-12-29, so treat the code as a pattern to reimplement rather than a package to depend on.

## Changes

- 2026-10-10 - Created from the evaluation-review resolution pass as the differentiated judge mechanism: the deterministic zero-token citation-fabrication gate ahead of an LLM judge.
- 2026-10-17 - Recorded the v0.3.0 release (2026-10-16): offset-span citations under the same fail-closed gate, and the project's first outside contribution (PR 12), with the release-pause caution updated.
- 2026-10-21 - Recorded the unreleased post-v0.3.0 fixes on main (2026-10-19) and re-verified the PyPI absence; the newest release is still v0.3.0.
- 2026-10-25 - Recorded the v0.3.1 release (2026-10-24), which shipped the three gate fixes previously tracked as unreleased on main; the PyPI absence re-verified.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart light-source markup (the light source carried the dark-theme parameter; it now points at the default chart).
- 2026-11-07 - Recorded the unreleased post-v0.3.1 gate fixes on main (both committed 2026-11-06): numeric normalization for signs, comparisons, thousands commas, and leading-dot decimals, and partial numbers, punctuation-only quotes, and glued ranges no longer counting as found; the PyPI absence re-verified and the newest release is still v0.3.1.
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched and live (the docs page, releases, tags, and the zero-thread HN search all unchanged), v0.3.1 re-confirmed as the newest release and the PyPI absence re-verified, and the third post-v0.3.1 gate fix recorded (committed 2026-11-13 from an OpenRouter breaker panel: unhashable ids, Unicode line breaks, and str subclasses), with the CI Python-3.9-floor pin alongside.
- 2026-11-14 - Recorded the v0.3.2 release (2026-11-14), which ships the unreleased gate fixes tracked since 2026-11-06 and 2026-11-13 (numbers inside longer numbers stop matching, signs, comparisons, thousands commas, and leading-dot decimals read correctly, unhashable ids and Unicode line breaks stop crashing the gate, and punctuation-only quotes are not found), with the ubuntu-24.04 CI pin in the same release and one README agent-setup docs commit after it.
- 2026-11-18 - Recorded the unreleased post-v0.3.2 gate fix committed 2026-11-16 (operator signs now count in the normalization, so "x = 5" is not a quote of "x != 5"); the newest release is still v0.3.2.
- 2026-11-21 - Recorded the v0.3.3 release (2026-11-21), which ships the operator-signs gate fix tracked since 2026-11-16 (`!=` normalizes to `≠`, one new test, 46 passing), and the PyPI arrival: the package now publishes 0.3.2 and 0.3.3 there (0.3.3 uploaded 2026-11-21), ending the git-URL-only distribution, with the distribution caution rewritten.
- 2026-11-24 - Rotation re-verification: every cited URL re-fetched and live (the repository and its API, the release line, the v0.3.0 notes, the docs page, the PyPI record still at 0.3.3 with 0.3.2 beside it, and the zero-thread HN search), nothing moved since the 2026-11-21 verification (v0.3.3 still the newest release, the default branch's last commit the release commit), and the opening install line corrected to the PyPI distribution the Status has carried since 2026-11-21.
- 2026-12-03 - Recorded the 2026-12-02 and 12-03 judge fail-closed fixes (PRs 19 and 20) and the quantitative-notation match fix (PR 18), and refreshed the activity line: pushed moved to 2026-12-03; v0.3.3 still the newest release.
- 2026-12-05 - Recorded the v0.3.4 release (2026-12-05: the fail-closed judge fixes of PRs 19 and 20, the quantity-preserving citation match of PR 18, and the revision-verdict fail-closed fix of PR 22) with 0.3.4 on PyPI the same day, and refreshed the activity line: pushed moved to 2026-12-05.
- 2026-12-07 - Rotation re-verification: every cited URL re-fetched and live (the repository and its API, the release line, the v0.3.0 notes, the docs page, the PyPI record at 0.3.4, and the zero-thread HN search), recorded the unreleased 2026-12-07 runnable LangChain example for audit_citation (PR 23, an outside contribution closing issue 11, with its README and docs lines and a test), and refreshed the activity line: pushed moved to 2026-12-07; v0.3.4 still the newest release.
- 2026-12-12 - Rotation re-verification: every cited URL re-fetched and live (the repository and its API, the release line, the v0.3.0 notes, the docs page, the PyPI record now at 0.3.5, and the zero-thread HN search re-confirmed), recorded the v0.3.5 release (2026-12-12: the gate reads any Mapping as a document store, not only a dict, PR 24, an outside contribution credited in the changelog), and refreshed the activity line: pushed moved to 2026-12-12.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched and live (the repository and its API, the release line, the v0.3.0 notes, the docs page, the PyPI record still at 0.3.5, and the zero-thread HN search), nothing moved since the 2026-12-14 verification (pushed still 2026-12-14, v0.3.5 still the newest release).
- 2026-12-23 - Recorded the death: the whole tonydzi GitHub account is gone as of 2026-12-23 (user, repository, releases, and docs page all 404), four days after every cited URL had answered live on the 2026-12-19 rotation, with the PyPI record surviving at 0.3.5 and its project URLs still pointing at the dead repository and docs site, the HN search re-confirmed at zero threads; the status moved to dead, the star-history chart dropped with the repository, the dead citations kept as evidence-of-absence records behind preflight-allow markers, and the dead-upstream caution added.
- 2026-12-29 - Recorded the reversal: the tonydzi account was restored by this re-check with the repository, all eight releases, and the docs page intact (the user record keeping its 2025-01-14 creation date), the default branch's head now the 2026-12-22 docs commit correcting statements the code does not support, and the status moved from dead back to dormant with the star-history chart restored and the death-window references re-annotated; PyPI still at 0.3.5, HN still at zero threads.
- 2026-12-30 - Refreshed the Status activity: the default branch moved 2026-12-30 with the minimum-evidence enforcement for normalized quote matches merged from an outside contribution (PR 25), added to the outside-contribution list; v0.3.5 stays the newest release.

## See also

- [deepeval](../deepeval/index.md) - the LLM-judged faithfulness metrics this gate pre-filters
- [Jevals](../jevals/index.md) - the typed-judge layer in the same category
- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins
- [Rethinking Code Review in the Age of LLMs](../../../rethinking-code-review-in-the-age-of-llms/index.md) - the corpus argument for cheap deterministic checks ahead of model judgment

## References

- https://github.com/tonydzi/verbatim-citation-gate - repository: README, two-stage design, test names, license; gone 2026-12-23 with the whole tonydzi account, restored intact by 2026-12-29 (re-fetched 2026-12-29)
- https://api.github.com/repos/tonydzi/verbatim-citation-gate - stars, forks, issues, creation and push dates as of 2026-10-11; 404 on 2026-12-23, restored 2026-12-29 with the pushed date at 2026-12-22
- https://api.github.com/repos/tonydzi/verbatim-citation-gate/releases - v0.2.0 (2026-08-25) and v0.1.0 (2026-08-04); 404 on 2026-12-23, all eight releases restored by 2026-12-29
- https://api.github.com/repos/tonydzi/verbatim-citation-gate/releases/tags/v0.3.0 - v0.3.0 (2026-10-16): the span_gate release notes and the first outside contribution (PR 12); 404 on 2026-12-23, restored by 2026-12-29
- https://tonydzi.github.io/verbatim-citation-gate/ - the docs page: two-stage diagram, known limits, and the self-styled lab attribution; gone 2026-12-23, restored by 2026-12-29 (title served 2026-12-29)
- https://pypi.org/pypi/verbatim-citation-gate/json - the PyPI registry record: 0.3.2 through 0.3.5 published, 0.3.5 newest, its project URLs pointing at the restored repository, issue tracker, and docs site (fetched 2026-11-21, re-fetched 2026-11-24, 2026-12-07, 2026-12-23, and 2026-12-29)
- https://hn.algolia.com/api/v1/search?query=verbatim-citation-gate&hitsPerPage=3 - the zero-thread community-footprint check (zero as of 2026-10-11, re-confirmed 2026-12-23 and 2026-12-29)
