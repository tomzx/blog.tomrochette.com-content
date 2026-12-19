---
title: Verbatim Citation Gate
created: 2026-10-10
updated: 2026-12-19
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
The docs page describes the maintainer as the Palo Alto AI Research Lab, a self-styled name; the repository itself belongs to a personal GitHub account (tonydzi), and no GitHub organization of that lab name exists as of 2026-10-11.

## Status

Active but barely adopted: 4 stars, 3 forks, and 5 open issues as of 2026-10-13, created 2026-07-24, pushed 2026-12-14 on a README version-and-test-count sync (v0.3.5 released 2026-12-12 carrying the gate fix that reads any Mapping as a document store, not only a dict, PR 24, an outside contribution credited in the changelog, after the 12-07 commits adding a runnable LangChain example for audit_citation, PR 23, an outside contribution closing issue 11 and unreleased, after the 12-02 and 12-03 commits making the judge fail closed on non-string output, low confidence, and conflicting verdicts, PRs 19 and 20, and preserving quantitative notation in citation matches, PR 18, then the 12-05 revision-verdict fail-closed fix, PR 22, released the same day), with eight releases (v0.3.5 on 2026-12-12, v0.3.4 on 2026-12-05, v0.3.3 on 2026-11-21, v0.3.2 on 2026-11-14, v0.3.1 on 2026-10-24, v0.3.0 on 2026-10-16, v0.2.0 on 2026-08-25, v0.1.0 on 2026-08-04) and CI running a tests workflow.
v0.3.1 (2026-10-24) released the three gate fixes that had sat on main since 2026-10-19 (whole-word quote matching, a balanced-JSON verdict parser, and a pytest source-path fix), and the package reached PyPI by 2026-11-21 with 0.3.2 and 0.3.3 published there (0.3.3 uploaded 2026-11-21) and 0.3.4 uploaded 2026-12-05, and 0.3.5 uploaded 2026-12-12, ending the git-URL-only distribution that had held since creation.
v0.3.2 (2026-11-14) released the gate fixes that had sat unreleased on main: two committed 2026-11-06 (the normalization now handles signs, comparisons, thousands commas, and leading-dot decimals in numbers, and partial numbers, punctuation-only quotes, and glued ranges no longer count as found) and the 2026-11-13 set out of a third breaker panel on OpenRouter (five of six models answered, each claim reproduced first: a real quote with an unhashable id now returns misattributed instead of not_found, Unicode line breaks rejoin, and str subclasses stop raising in the verdict cache), with the CI image pin (ubuntu-24.04) that keeps the declared Python 3.9 floor under test shipping in the same release, one docs commit (a README agent-setup protocol fix) landing after it, and the 2026-11-16 operator-signs gate fix (a quote's operator signs now count) shipping in v0.3.3, which names it: `!=` normalizes to `≠`, so "x = 5" is not a quote of "x != 5" (found by the project's breaker panel, one new test, 46 passing).
v0.3.4 (2026-12-05) released the fail-closed judge fixes and the quantity-preserving citation match: a judge reply revised to a verdict outside the vocabulary (PR 22), a non-string `llm_call` result or a NaN, infinite, boolean, or out-of-range confidence (PR 19), and conflicting JSON verdicts (PR 20) all fail closed to `unrelated` at confidence 0.0, and quotes keep quantities such as `10⁶` and `5½` (PR 18); PRs 19, 20, and 22 each came from an outside contributor.
v0.3.0 adds a `span_gate` that applies the same fail-closed treatment to citations given as character offsets, rejecting unresolvable spans instead of silently clipping them, and it is the project's first outside contribution (PR 12, closing issue 9).
A Hacker News search returns zero threads as of 2026-10-11, so the adoption signal here is still thin: a solo project with a clean mechanism whose first independent involvement arrived through that October contribution.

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

- Near-zero adoption: 4 stars and zero discussion as of 2026-10-11, with the October v0.3.0 contribution the only outside involvement on record, so treat it as a promising pattern to copy, not a dependency to trust.
- Exact-verbatim matching misses legitimate paraphrase and cross-sentence citations by design, so it fits quote-style citation systems only.
- The distribution now includes PyPI (0.3.2 and 0.3.3 as of 2026-11-21) after months as a git-URL install, and the release train ran twice in August, paused, then resumed in October with v0.3.0 and v0.3.1 and kept moving since.
- The "Palo Alto AI Research Lab" branding on the docs is uncorroborated by any organization, funding, or publication record a reader can check.

## Pricing

Does not apply: MIT-licensed, free, stage one costs zero tokens and stage two costs whatever model you attach.

## Compared to

- [deepeval](../deepeval/index.md): its faithfulness metrics judge grounding with an LLM on every check; choose Verbatim Citation Gate to make the deterministic substring check absorb the obvious fabrications first, and keep deepeval for everything non-verbatim.
- [Jevals](../jevals/index.md): typed decision-model judges that calibrate per question; Jevals is the general judge layer, this gate is the free pre-filter that shrinks what any judge sees.
- [Phoenix](../phoenix/index.md): RAG evals and tracing at platform scale; run the platform for visibility and bolt this gate onto the citation path where fabrication actually hurts.

## Bottom line

**Recommended as a pattern and a small library for quote-citing pipelines: adopt the two-stage order (deterministic verbatim check, then skeptical judge) even if you reimplement it.**
Not for paraphrase-tolerant citation systems, and not as a battle-tested dependency until someone other than the author has run it.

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

## See also

- [deepeval](../deepeval/index.md) - the LLM-judged faithfulness metrics this gate pre-filters
- [Jevals](../jevals/index.md) - the typed-judge layer in the same category
- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins
- [Rethinking Code Review in the Age of LLMs](../../../rethinking-code-review-in-the-age-of-llms/index.md) - the corpus argument for cheap deterministic checks ahead of model judgment

## References

- https://github.com/tonydzi/verbatim-citation-gate - repository: README, two-stage design, test names, license
- https://api.github.com/repos/tonydzi/verbatim-citation-gate - stars, forks, issues, creation and push dates as of 2026-10-11
- https://api.github.com/repos/tonydzi/verbatim-citation-gate/releases - v0.2.0 (2026-08-25) and v0.1.0 (2026-08-04)
- https://api.github.com/repos/tonydzi/verbatim-citation-gate/releases/tags/v0.3.0 - v0.3.0 (2026-10-16): the span_gate release notes and the first outside contribution (PR 12)
- https://tonydzi.github.io/verbatim-citation-gate/ - the docs page: two-stage diagram, known limits, and the self-styled lab attribution
- https://pypi.org/pypi/verbatim-citation-gate/json - the PyPI registry record: 0.3.2 through 0.3.4 published with the project's own repository and docs URLs (fetched 2026-11-21, re-fetched 2026-11-24 and 2026-12-07)
- https://hn.algolia.com/api/v1/search?query=verbatim-citation-gate&hitsPerPage=3 - the zero-thread community-footprint check as of 2026-10-11
