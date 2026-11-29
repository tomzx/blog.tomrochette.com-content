---
title: BAML
created: 2026-10-11
updated: 2026-11-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, hybrid-execution, structured-outputs, dsl, validation, agents]
readability: 3
audience_notes: >
  Engineers choosing a typed-output mechanism who want to know where a language-level approach sits
  against Instructor, Outlines, and the decision-model wave. Assumes you know JSON Schema and what
  validate-and-retry means.
---

BAML is an Apache-2.0, Rust-implemented programming language for agent code from Boundary, where an LLM call is a native function whose prompt is the body and whose return type is the schema, now grown into a full toolchain (CLI, LSP, tests, binaries, generated SDKs) positioned as "the programming language for agents".

**Its claim on this category is the guarantee mechanism, not the toolchain: the error-correcting structured-output parser from its 2023 origin survives, so typed values come from validating and repairing model output after the fact, the same class as Instructor, expressed in a language instead of a library.**

## What it is

A TypeScript-flavored language with runtime types and no `any` ("opne" fails before runtime when a status field says open or closed), typed error sets, exhaustive pattern matching, Go-style green threads without function coloring, filesystem-based namespaces with no imports, and tests and testsets as code, including quorum runners that rerun nondeterministic calls and require a majority of passes.
The toolchain: `brew install baml`, then `baml init`, `baml agent install` (a version-matched BAML skill for Claude Code and Codex), `baml run` (any function becomes a CLI), `baml describe` (AST-aware discovery for agents), `baml test`, `baml pack` (standalone binaries, 12.1 MB against Bun's 63.1 MB), an LSP for Zed and JetBrains, VS Code and Cursor support, and a browser playground.
`baml generate` emits typed Python and TypeScript SDKs, so an existing application calls BAML functions through Pydantic v2 models; `baml-py` and the `@boundaryml/baml` npm package carry the runtime.
Boundary, a Seattle company, also runs Agent Tries BAML, thousands of simulated agents measuring how hard the language is for agents to use, with a public arena comparing skill versions.

## Status

**Large, very active, and mid-pivot: the structured-output library that launched in 2023 is now a language, and the docs churn of that pivot is visible.**
9,408 stars (recorded 2026-10-15), 522 forks and 367 open issues as of 2026-11-24, created 2023-10-06, pushed 2026-11-28 (default branch read 2026-11-29), as of 2026-11-24 (GitHub API).
The `baml-language` release train reached 0.23.0 (2026-10-26), the first stable since 0.22.2 (2026-10-13), with the 0.22.3 nightlies ending at the 20261024 build and no stable 0.22.3 ever shipping; the 0.23.1 nightly train then ran through the 20261104.a build (published 2026-11-05) before the stable train resumed: 0.24.0 landed 2026-11-05 together with the first `baml-wrapper` release (0.3.0, the baml-in-baml feature going to production), and 0.25.0, 0.25.1 (with wrapper 0.3.1), and 0.25.2 all shipped 2026-11-06, alongside a new `baml-action` GitHub Action, `@trace.redact` for classes and class fields, and `@json` attributes that let a class skip its JSON override (the last two on `canary` at the time and shipped in 0.26.0); the stable train then held at 0.25.2 while the 0.25.3 nightly line ran on through the 20261108.a build (published 2026-11-09), the 20261109.a build (published 2026-11-10), the 20261110.a build (published 2026-11-11), the 20261112.a build (published 2026-11-13), the 20261113.a build (published 2026-11-14), the 20261114.a build (published 2026-11-15), the 20261115.a build (published 2026-11-16), and the 20261116.a build (published 2026-11-17), closing when the stable train moved to 0.26.0 (published 2026-11-21; its release post, added to the repository 2026-11-23, lists tuples, hot swapping through `baml run --hot`, `baml.sync.atomic`, the `@trace.redact` and `@json` attributes, one shared parser and syntax tree with a new formatter, a redesigned CLI whose old flag spellings are removed rather than deprecated (one global `--output-format`, exit codes 0, 1, and 2), long-context and custom-header options on a `typesafeai.Client`, programs the post says run nearly twice as fast, and VM garbage-collection work: a gcbench benchmark, configurable heap growth, and a lower default min_growth), with the wrapper track meanwhile moving to baml-wrapper 0.4.0 (released 2026-11-13), and a fresh 0.26.1 nightly line opening at the 20261120.a build (published 2026-11-21), the stable train holding at 0.26.0 while the default branch gained the release post and a parser follow-up on 2026-11-23 (#5749: identifiers may contain hyphens, a byte-order mark reads as whitespace, and deep nesting is bounded instead of crashing the compiler), and the project remains pre-1.0 by its own statement.
Main carried an unreleased batch at the 2026-11-25 read (eight commits since 2026-11-24, none past the 0.26.1 nightly line's 20261120.a build): BEP-088's client side (#5734, merged 2026-11-24), where every build run with Boundary credentials registers itself with BCS (the BoundaryML/bcs server) and uploads the formatted source its hash was taken over; the interface-view operator renamed from `.as<T>` to `.upcast<T>()` (#5764, merged 2026-11-24, typing and runtime behaviour unchanged); alias-typed fields resolved in chained paths (#5761); the default OpenAI images model moved to gpt-image-2.6-sunburst (#5767); and OpenAI chat-completions clients sending a PDF URL as a URL (#5769).
The batch grew through 2026-11-27 and two nightlies carry it: the 0.26.1 line's 20261126.a build (published 2026-11-27) and 20261127.a build (published 2026-11-28) ship retry of requests the provider rejected with an HTTP status (#5768), `schema_attempts` defaulting to 1 so a reply that fails to parse makes one request rather than several (#5770, a default worth knowing before upgrading), packed binaries respecting `BAML_LOG` (#5757), spread in list and map literals (#5765), and a fix stopping E0097 flagging a throws clause that names a type alias (#5788), with no stable release past 0.26.0.
The npm runtime moved 1,640,952 downloads in npm's trailing-month window (2026-10-24 to 2026-11-22, the newest window npm serves as of 2026-11-24), still the category's largest distribution after the vendor APIs themselves.
The community footprint is thinner than the numbers suggest: the 2024 Show HN drew 18 points, a July 2026 thread on the language repositioning drew 8, and the former clients documentation path (docs.boundaryml.com/clients) returns 404 as of 2026-10-11, a casualty of the pivot.
The default branch moved from `main` to `canary` in the same window, which broke raw-README links pinned to `main` until re-pointed.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=BoundaryML/baml&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=BoundaryML/baml&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=BoundaryML/baml&type=date&legend=top-left" />
</picture>

## Strengths

- **The language is the validation story**: with runtime types and no unchecked casts, an invalid state cannot compile, which moves part of the correctness burden from prompt engineering to the type checker.
- LLM calls compose with ordinary code as first-class functions, so the same function is testable, traceable, and packable, and the generated Python and TypeScript SDKs keep adoption incremental.
- `baml describe` and the installed agent skill are agent-first tooling done properly: an agent reads resolved definitions and call sites instead of grepping whole files.
- The Agent Tries BAML arena is the only published agent-usability harness any member of this category runs against its own interface.

## Cautions

- **Pre-1.0 with a recent identity change**: the language pivot orphaned the older documentation (the clients page 404s), so provider coverage that was once documented, including local-model clients, is not verifiable at a stable URL this run.
- The guarantee is still post-hoc: the parser repairs imperfect output, but a confused model can still loop inside technically valid responses, the same failure the decoding-time columns eliminate.
- One company stewards the language, the hosted playground, the skill, and the eval arena, with 367 open issues as of 2026-11-08 against a single-vendor maintenance surface.
- No package manager yet, by the project's own statement, so reusable code distribution and its supply-chain questions are still being designed.
- Source upload now happens by default when Boundary credentials are present: since #5734 (merged 2026-11-24, unreleased at this read), every `baml run`, `baml test`, `baml pack`, and `baml generate` build registers with BCS and uploads its formatted source, the `upload_source` opt-out leaves the build registration on, and packed artifacts embed the repository's remote, branch, and commit.

## Pricing

Pricing does not apply: the language, toolchain, and SDKs are free and Apache-2.0.
Boundary sells nothing at a listed price as of 2026-10-11 and offers a free 45-minute onboarding session through an early-access program; your model providers bill the calls.

## Compared to

- [Instructor](../instructor/index.md): the same validate-and-recover class, as a Python library in your process; BAML is the language-shaped version, with the repair parser baked into the runtime and typed errors from the compiler.
- [Outlines](../outlines/index.md): Outlines constrains decoding so an invalid token is never drawn; BAML lets the model speak and repairs the result, which is the cheaper integration and the weaker guarantee.
- [Atomic Agents](../atomic-agents/index.md): the framework answer to composing many typed calls in Python; BAML composes them in one language with one toolchain instead.

## Bottom line

**Recommended for teams starting agent-native codebases who want typed LLM calls with agent-first tooling and can accept pre-1.0 churn on a single vendor's language.**
Not for anyone who needs decoding-time guarantees (Outlines or the vendor strict modes), a battle-tested library inside an existing Python service (Instructor), or a stable documented provider matrix today.
My disagreeable claim: BAML is the strongest bet in this category that the structured-output library era ends in absorption, that validation stops being something you import and becomes a property of the language your agents write.

## Changes

- 2026-10-11 - Created after the resolution scan flagged it as the structured-output peer of Instructor and Outlines, with the post-hoc parser guarantee and the pivot's documentation churn recorded as the central cautions.
- 2026-10-15 - The baml-language release train moved from the 0.21.x series to 0.22.2 (2026-10-13) with 0.22.3 nightlies; refreshed stars to 9,408 and the pushed date to 2026-10-15.
- 2026-10-18 - Rotation re-verification: every cited URL re-fetched, the repository's default branch moved from `main` to `canary` (the raw-README reference re-pointed, the old URL 404s), the nightly train confirmed running through the 20261016 build with no stable 0.22.3, pushed date moved to 2026-10-17, and the npm month figure refreshed to 1,041,641 (ending 2026-10-16); both HN threads re-confirmed at 18 and 8 points.
- 2026-10-20 - Volatile re-verification after the 2026-10-20 push: the nightly train continues through the 20261018 build (published 2026-10-19), still no stable 0.22.3, pushed date moved to 2026-10-20, open issues re-read at 400, and the npm month figure refreshed to 1,019,496 (ending 2026-10-18).
- 2026-10-24 - Volatile re-verification after the 2026-10-24 push: the nightly train continues through the 20261022 build (published 2026-10-23), still no stable 0.22.3, pushed date moved to 2026-10-24, open issues re-read at 364, and the npm month figure refreshed to 972,279 (ending 2026-10-22).
- 2026-10-25 - Volatile re-verification after the 2026-10-25 push: the nightly train continues through the 20261024 build (published 2026-10-25), still no stable 0.22.3, pushed date moved to 2026-10-25, open issues re-read at 362, and the npm month figure re-read unchanged at 972,279 (ending 2026-10-22).
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Volatile re-verification after the 2026-10-26 push: baml-language 0.23.0 released (2026-10-26, the first stable since 0.22.2, the 0.22.3 nightlies ended with no stable 0.22.3 shipped), open issues re-read at 366, pushed date moved to 2026-10-26, and the star-history chart's light source corrected (it wrongly carried the dark-theme parameter).
- 2026-10-27 - Volatile re-verification after the 2026-10-27 push: a 0.23.1 nightly train opened (baml-language-0.23.1-nightly.20261025.a, published 2026-10-26), open issues re-read at 371 and forks at 503, pushed date moved to 2026-10-27, and the npm month figure refreshed to 937,738 (ending 2026-10-26, with zero-days inside the window).
- 2026-10-30 - Volatile re-verification after the 2026-10-28 to 10-30 pushes: the 0.23.1 nightly train continues through the 20261028.a build (published 2026-10-29), still no stable 0.23.1, open issues re-read at 360, and the pushed date moved to 2026-10-30.
- 2026-11-01 - Volatile re-verification after the 2026-10-31 push: the 0.23.1 nightly train continues through the 20261030.a build (published 2026-10-31), still no stable 0.23.1, forks re-read at 506 and open issues at 366, the pushed date moved to 2026-10-31, and the npm trailing-month window re-read at 1,102,985 (2026-09-30 to 2026-10-29, the newest window npm serves).
- 2026-11-05 - Volatile re-verification after the 2026-11-03 to 11-05 pushes: the 0.23.1 nightly train continues through the 20261103.b build (published 2026-11-04), still no stable 0.23.1, forks re-read at 512 and open issues at 370, the pushed date moved to 2026-11-05, and the npm trailing-month window re-read at 1,162,193 (2026-10-05 to 2026-11-03).
- 2026-11-07 - Volatile re-verification after the 2026-11-06 to 11-07 pushes: the stable train resumed, baml-language 0.24.0 released 2026-11-05 together with the first baml-wrapper release (0.3.0, baml-in-baml to production), then 0.25.0, 0.25.1 (with wrapper 0.3.1), and 0.25.2 all on 2026-11-06, the 0.23.1 nightly train having ended at the 20261104.a build (published 2026-11-05), plus a baml-action GitHub Action, `@trace.redact` for classes and class fields, and `@json` class attributes on `canary` unreleased past 0.25.2; forks re-read at 514 and open issues at 367, the pushed date moved to 2026-11-07, and the npm trailing-month window re-read at 1,309,425 (2026-10-07 to 2026-11-05).
- 2026-11-08 - Volatile re-verification after the 2026-11-08 push: a fresh 0.25.3 nightly line opened at the 20261106.a build (published 2026-11-07, the first nightly since the stable train resumed), the stable train holding at 0.25.2; forks and open issues re-read unchanged (514 and 367), the pushed date moved to 2026-11-08, and the npm trailing-month window re-read at 1,271,349 (2026-10-09 to 2026-11-07).
- 2026-11-11 - Volatile re-verification after the 2026-11-11 push: the 0.25.3 nightly train continues through the 20261109.a build (published 2026-11-10), the stable train holding at 0.25.2; forks re-read at 515 and open issues at 364, the pushed date moved to 2026-11-11, and the npm trailing-month window re-read at 1,328,422 (2026-10-11 to 2026-11-09).
- 2026-11-13 - Volatile re-verification after the 2026-11-13 pushes: the 0.25.3 nightly train continues through the 20261110.a build (published 2026-11-11), the stable train holding at 0.25.2; forks re-read at 518 and open issues at 383, the pushed date moved to 2026-11-13, and the npm trailing-month window re-read at 1,387,816 (2026-10-13 to 2026-11-11).
- 2026-11-14 - Volatile re-verification after the 2026-11-14 pushes: baml-wrapper 0.4.0 released (2026-11-13, the wrapper track's first move past the 0.3.x line) with the 0.25.3 nightly train continuing through the 20261112.a build (published 2026-11-13), the stable train holding at 0.25.2; forks re-read at 519 and open issues at 381, the pushed date moved to 2026-11-14, and the npm trailing-month window re-read at 1,398,759 (2026-10-14 to 2026-11-12).
- 2026-11-15 - Volatile re-verification after the 2026-11-15 push: the 0.25.3 nightly train continues through the 20261113.a build (published 2026-11-14), the stable train holding at 0.25.2; forks re-read unchanged at 519 and open issues at 382, the pushed date moved to 2026-11-15, and the npm trailing-month window re-read at 1,482,629 (2026-10-16 to 2026-11-14).
- 2026-11-18 - Volatile re-verification after the 2026-11-18 push: the 0.25.3 nightly train continues through the 20261114.a (published 2026-11-15), 20261115.a (published 2026-11-16), and 20261116.a (published 2026-11-17) builds, the stable train holding at 0.25.2 and the wrapper track holding at 0.4.0; forks re-read at 520 and open issues at 365, the pushed date moved to 2026-11-18, and the npm trailing-month window re-read at 1,480,670 (2026-10-18 to 2026-11-16).
- 2026-11-20 - Volatile re-verification after the 2026-11-20 push: no new release past the 20261116.a nightly build, the stable train holding at 0.25.2 and the wrapper track at 0.4.0; forks re-read at 522 and open issues at 362, the pushed date moved to 2026-11-20, and the npm trailing-month window re-read at 1,617,960 (2026-10-20 to 2026-11-18).
- 2026-11-21 - Volatile re-verification after the 2026-11-21 push: the stable train moved to baml-language 0.26.0 (published 2026-11-21, closing the 0.25.3 nightly line at its 20261119.a build), a release whose landing window carried VM garbage-collection work (a gcbench benchmark, configurable heap growth, a lower default min_growth); forks re-read at 523 and open issues unchanged at 362, the pushed date moved to 2026-11-21, and the npm trailing-month window re-read at 1,691,488 (2026-10-21 to 2026-11-19).
- 2026-11-22 - Volatile re-verification: a fresh 0.26.1 nightly line opened at the 20261120.a build (published 2026-11-21T09:09 UTC, the first nightly past the 0.26.0 stable), the stable train holding at 0.26.0 and the wrapper track at 0.4.0; forks re-read at 524 and open issues unchanged at 362, and the npm trailing-month window re-read at 1,681,907 (2026-10-23 to 2026-11-21).
- 2026-11-24 - Rotation re-verification, every cited URL re-fetched and live: the 0.26.0 release post (dated 2026-11-20, added to the repository 2026-11-23) records the release's content, so `@trace.redact` and `@json` moved from unreleased to shipped in 0.26.0, with tuples, `baml run --hot`, `baml.sync.atomic`, the shared parser and formatter, the breaking CLI redesign, and the `typesafeai.Client` options added, and the 2026-11-23 parser follow-up (#5749) recorded with no release past the 20261120.a nightly; forks re-read at 522 and open issues at 367, the pushed date moved to 2026-11-24, and the npm trailing-month window re-read at 1,640,952 (2026-10-24 to 2026-11-22).
- 2026-11-25 - Volatile re-verification after the pushed_at move to 2026-11-25: main's unreleased batch records BEP-088's client side (#5734, merged 2026-11-24), where every build with Boundary credentials registers with BCS and uploads its formatted source unless `upload_source` is opted out, and the interface-view operator's rename from `.as<T>` to `.upcast<T>()` (#5764), with alias-typed fields resolved in chained paths (#5761), the default OpenAI images model moved to gpt-image-2.6-sunburst (#5767), and PDF URLs accepted by OpenAI chat-completions clients (#5769); no tagged release past the 0.26.1 nightly's 20261120.a build carries it, and a source-upload caution was added.
- 2026-11-29 - Volatile re-verification after the pushed_at move to 2026-11-28: the 0.26.1 nightly line ran on through its 20261126.a and 20261127.a builds (published 2026-11-27 and 11-28), which carry retry of provider-rejected HTTP statuses (#5768), `schema_attempts` defaulting to 1 so a reply that fails to parse makes one request (#5770), packed binaries respecting `BAML_LOG` (#5757), spread in list and map literals (#5765), and the E0097 throws-clause fix (#5788); no stable release past 0.26.0.

## See also

- [Instructor](../instructor/index.md) - the library member of the same validate-and-recover class
- [Outlines](../outlines/index.md) - the decoding-time counterpoint that removes the failure BAML repairs
- [Atomic Agents](../atomic-agents/index.md) - the framework layer built on Instructor
- [Hybrid Execution Feature Matrix](../hybrid-execution-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/BoundaryML/baml - repository facts: 9,408 stars as of 2026-10-15, 522 forks and 367 open issues, Apache-2.0, Rust, created 2023-10-06, pushed 2026-11-28, default branch `canary` (GitHub API, as of 2026-11-29)
- https://raw.githubusercontent.com/BoundaryML/baml/canary/README.md - the positioning, runtime types, toolchain list, and install commands (the README moved to the `canary` default branch; re-fetched there 2026-10-18 after the `main` URL went 404)
- https://boundaryml.com/explore.md - the language tour: runtime types, typed errors, green threads, LLM calls as functions, the error-correcting parser, testsets and quorums, the supply-chain statement, and the Agent Tries BAML arena
- https://boundaryml.com/quickstart - the toolchain walkthrough: brew install, baml init, agent skill install for Claude Code and Codex, LSP and playground
- https://api.github.com/repos/BoundaryML/baml/releases - baml-language 0.21.0 (2026-10-08), 0.22.2 (2026-10-13), the 0.22.3 nightly train ending at the 20261024 build, 0.23.0 (2026-10-26), the 0.23.1 nightly train through the 20261104.a build, 0.24.0 and baml-wrapper 0.3.0 (2026-11-05), 0.25.0, 0.25.1, and 0.25.2 with baml-wrapper 0.3.1 (2026-11-06), the 0.25.3 nightly line running through the 20261106.a (2026-11-07), 20261108.a (2026-11-09), 20261109.a (2026-11-10), 20261110.a (2026-11-11), 20261112.a (2026-11-13), 20261113.a (2026-11-14), 20261114.a (2026-11-15), 20261115.a (2026-11-16), and 20261116.a (2026-11-17) builds with the 20261119.a build published 2026-11-20, baml-wrapper 0.4.0 (2026-11-13), baml-language 0.26.0 (2026-11-21), and the 0.26.1 nightly line opening at the 20261120.a build (published 2026-11-21) (re-fetched 2026-11-24, no release past the 20261120.a build)
- https://boundaryml.com/blog/baml-0.26.0 - the 0.26.0 release post: tuples, hot swapping, the `baml.sync` tools, the `@json` and `@trace.redact` attributes, the new parser and formatter, the breaking CLI redesign, and the `typesafeai.Client` options (fetched 2026-11-24)
- https://api.npmjs.org/downloads/point/last-month/@boundaryml/baml - 1,640,952 downloads in npm's trailing-month window, 2026-10-24 to 2026-11-22, the newest window npm serves as of 2026-11-24 (re-fetched 2026-11-24)
- https://hn.algolia.com/api/v1/search?query=BAML%20boundary&tags=story - the footprint scan: an 18-point 2024 Show HN and an 8-point July 2026 repositioning thread (re-fetched 2026-11-24)
- https://github.com/BoundaryML/baml/pull/5734 - the BEP-088 client-side pull request (merged 2026-11-24, fetched 2026-11-25): build registration with BCS and source upload, their origins, and the `upload_source` opt-out
- https://github.com/BoundaryML/baml/pull/5764 - the interface-view operator rename pull request (merged 2026-11-24, fetched 2026-11-25): `.as<T>` to `.upcast<T>()`, typing and runtime behaviour unchanged
