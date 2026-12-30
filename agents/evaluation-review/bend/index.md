---
title: Bend
created: 2026-12-14
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, programming-language, proof-checking, ai-code, verification]
readability: 3
audience_notes: >
  Engineers whose coding agents write code nobody fully reads, who want the compiler rather than a reviewer to block the mistakes.
  Assumes you know what a proof assistant and a type system are.
---

Bend is the bendlang organization's Apache-2.0 programming language, a Python-syntax language that compiles to fast native code and to the GPU, whose compiler blocks AI mistakes by demanding a machine-checked proof whenever an edit could break a rule declared in the project's LAWS.bend.

**The judged object is AI-written code: instead of reviewing what the agent wrote, you declare what must stay true, and a deterministic proof checker refuses every edit that cannot prove it keeps your laws.**

## What it is

A compiled language pitched at the post-AGI workflow: the site's own instructions tell you to paste a snippet into AGENTS.md telling your coding agent to run `bend guide` to learn the language, keep LAWS.bend, and run `bend PROOF.bend` before committing.
Laws are rules the app must not break; when an edit could break one, the compiler demands a mathematical proof, and an edit without one does not run.
The same compiler is pitched as a fast checker (the README benchmarks it against Isabelle, Agda, Lean, and Rocq on check speed, claiming under a second where others take minutes) and a fast runtime (against C on one core and CUDA on many, with the whole language running on the GPU).
The launch thread names the lineage: commenters point to HigherOrderCO/Bend1 as the old repository and credit Victor Taelin, whose programming-language research the project builds on; Bend 2 is the rewrite under the bendlang organization.
Install is a curl-piped script from bend-lang.com, and the license is Apache-2.0.

## Status

Young in this form and heavily starred: 26,325 stars and 860 forks as of 2026-12-14, the repository created 2023-08-29, pushed 2026-12-18 (the default branch's latest commits, 2026-12-18: a constant array built once in C so `Array.clone` no longer treats it as a bare operand, PR 2428, after 2026-12-16: the segment bank leaving arm64's x9 to a pad so a page-sized frame builds, PR 2426, after 2026-12-15: `Window.paste` and `Window.copy` reading and writing the clipboard's text, PRs 2422 and 2423, `IO.zone` naming the computer's time zone, PR 2421, and a fix keeping Command-key presses from getting lost), with v2.0.41 released 2026-12-10 and no archive or deprecation notice.
The Bend 2 launch drew a 616-point Hacker News thread (2026-09-17, posted by nicolas-siplis), one of the largest footprints of anything in this category.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=bendlang/bend&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=bendlang/bend&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=bendlang/bend&type=date&legend=top-left" />
</picture>

**The community reception carries performance skepticism: the thread's early top comment challenges the claim of compile times outperforming LLVM alongside runtimes outperforming C, and the speed numbers on both axes are the project's own benchmark charts, not third-party measurements.**

## Strengths

- The gate is deterministic and model-free: a proof checker cannot be sweet-talked the way an LLM judge can, and it sits at edit time, before anything runs.
- Laws are readable project artifacts: the rules live in LAWS.bend, which you can version and review, not in a prompt.
- One artifact carries three jobs: the language is also the runtime, so verified code runs at compiled speed on CPU or GPU.
- The workflow targets coding agents explicitly: the install page ships the AGENTS.md snippet, so adopting it inside an agent loop is the documented path.

## Cautions

- Every performance claim is self-published: the checker and runtime benchmarks are the project's own charts, and the launch thread's early top comment disputes exactly that.
- Adopting it means writing new code in a new language, and nothing here checks the Python, TypeScript, or Rust your agents already write.
- Young in this form: Bend 2 launched 2026-09-17, so syntax, checker, and tooling will move, and the curl-pipe install is the default path.
- The proof obligation moves trust from the code to the proof: the agent writes both the implementation and its correctness argument, so a weak law file weakens the whole gate.

## Pricing

Free and open source under Apache-2.0.
No paid tier is recorded (as of 2026-12-14).

## Compared to

- [Millennium Harness](../millennium-harness/index.md): the standalone proof gate for AI-written Lean 4 and Dafny solutions; Bend is the same gate built into a language, so it judges code in Bend rather than proofs in an existing language.
- Lean and Rocq: mature proof assistants where the proof is the point; Bend's proof system is a means to run untrusted AI-written code fast, and its pitch is the checker's speed.
- [Verbatim Citation Gate](../verbatim-citation-gate/index.md): the same cheap-deterministic-first instinct pointed at citations; both refuse to pay a model to check what a machine can check exactly.

## Bottom line

**Recommended for greenfield tools where an agent writes the code, a wrong assumption is expensive, and adopting a new language is acceptable, because it moves the review gate from a human read to a compiler-enforced proof.**
Not for teams whose agents write in existing languages, and not yet for anyone who needs third-party-verified performance numbers.

## Changes

- 2026-12-14 - Created, resolving the owner's 2026-12-14 star as the category's second proof-gate member beside Millennium Harness.

- 2026-12-16 - Refreshed the activity line: pushed moved to 2026-12-15 with the clipboard `Window.paste` and `Window.copy` pair (PRs 2422 and 2423), `IO.zone` (PR 2421), and the Command-key fix; v2.0.41 still the newest release.
- 2026-12-19 - Refreshed the activity line: pushed moved to 2026-12-18 with the constant-array C build fix (PR 2428) after the arm64 segment-bank pad fix (PR 2426, 2026-12-16); v2.0.41 still the newest release.

- 2026-12-25 - Rotation re-verification: every cited URL re-fetched and live, all claims re-confirmed unchanged (pushed still 2026-12-18, v2.0.41 still the newest release, the launch thread still 616 points, the site still shipping the AGENTS.md snippet and the curl-pipe install, and the README's Isabelle, Agda, Lean, and Rocq checker comparisons intact).

- 2026-12-30 - Rotation re-verification: every cited URL re-fetched and live, all claims re-confirmed unchanged (pushed still 2026-12-18, v2.0.41 still the newest release, the launch thread still 616 points, and the site still shipping the AGENTS.md snippet and the curl-pipe install).

## See also

- [Millennium Harness](../millennium-harness/index.md) - the standalone proof gate over AI-written proofs, this note's closest precedent
- [Verbatim Citation Gate](../verbatim-citation-gate/index.md) - the deterministic-first judge pattern Bend shares
- [HermesGate](../hermes-gate/index.md) - the receipt-bound completion gate on the other side of the agent loop
- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/bendlang/bend - repository and README: the laws-and-proofs mechanics, the checker and runtime targets, Apache-2.0, counts as of 2026-12-14
- https://bend-lang.com - the site: install, the AGENTS.md snippet for coding agents, and the laws-and-proofs pitch
- https://github.com/bendlang/bend/releases/tag/v2.0.41 - the newest release (2026-12-10)
- https://news.ycombinator.com/item?id=49746163 - the 616-point launch thread (2026-09-17) and its performance skepticism, including the pointers to HigherOrderCO/Bend1 and Victor Taelin
- https://github.com/bendlang/bend/blob/main/LICENSE - the Apache-2.0 license text
