---
title: Geoffrey Huntley
created: 2026-09-24
updated: 2026-12-27
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, people, publications, coding-agents, agentic-engineering, automation]
readability: 3
audience_notes: >
  Engineers who keep hearing about the Ralph loop and want to know who created it, what the technique actually is, and how far to trust the claims.
  Assumes you have run a coding agent such as Claude Code or Amp at least once and understand what a context window is.
---

Geoffrey Huntley is an Australian software engineer (near San Francisco per his now page) who writes at ghuntley.com and created the Ralph loop, the while-loop technique for running coding agents autonomously that spread across the community in 2025.

**He is the voice that reduces agentic engineering to its smallest reproducible unit, one bash loop plus prompt discipline, and his value is the concrete method and the deliberate-practice mindset around it; his limit is a maximalist register that packages forecasts as settled facts.**

## What it is

A personal Ghost blog plus workshops, speaking, and media pages, where he publishes essays on coding agents, context engineering, and the economics of AI-generated software.
His signature artifact is Ralph, a technique named after Ralph Wiggum whose purest form is `while :; do cat PROMPT.md | claude-code ; done`, run until a plan file is exhausted.
The technique comes with real engineering rules: one task per loop, specifications as files, subagent fan-out for search and writing, tests and type systems as back pressure, and git loop-backs so each iteration can verify itself.
He frames the same idea at civilization scale with the slogan "AGI = artificial stupidity x infinite persistence", which community threads now quote back as shorthand.

## Status

Active with the fastest pulse of the window: fourteen essays between October 2 and 21, led since 2026-12-14 by "automatically verifying software via loops of agony" ([2026-12-14](https://ghuntley.com/agony/), the Dune agony-box essay: how he automatically verifies AI-generated software, a litmus test for formal-methods grifters, and his five months working under Antithesis CEO Will Wilson), which ended the second quiet stretch and sits above "the answer to ai is engineering" ([2026-11-11](https://ghuntley.com/answer/), his AI DevCon New York talk write-up: security take-off as the new normal, most open-source libraries no longer needed because agents can rebuild what they touch, and a Nix overlay that patches the whole world, with a bonus round on loops, back pressure, and property-based testing), which ended the first pause and sits above "patch the planet" ([2026-10-21](https://ghuntley.com/patch/), the eMudhra certificate-compromise response, where a Nix overlay plus one agent prompt patched his whole fleet and an AGENTS.md reminder line schedules the automatic back-out once upstream lands), before "pooling OpenAI subscriptions and bypassing regional inference capacity limits", the State of Agentic Coding #11 conversation with Armin Ronacher and Ben Vinegar (the curiosity test, DHH coming around, durable agents, a Lisp you program by talking to it, and why the labs cannot afford to fail), and "revisiting some of my priors about openclaw", before "a new model for open source: closed to pull requests, open to remix." ([2026-10-15](https://ghuntley.com/remix/), the Remix Model: from now on he disables pull requests on his released code and keeps discussions open, arguing that with agents the valuable unit is an idea anyone can re-apply as a Nix overlay rather than a patch claiming his review time, the first concrete OSS-governance proposal to come out of the loop thesis), before "nobody should type code by hand anymore. here's what's left." ([2026-10-13](https://ghuntley.com/agency/), the write-up of his four-part conversation on Josh Wulf's Agentic Engineering show: the models stopped being the constraint a long time ago, what is left is vision, verification, and agency, and the instruction to delete your skill packs and put the whole system under test), before "unikernels were hard. key word: were." ([2026-10-11](https://ghuntley.com/unikernels/), the write-up of his pub conversation with Justin Cormack of MirageOS: the friction that made unikernels hard is gone because agents can port the missing libraries, the operating system is design debt, and a shell-free attack surface matters now that the model weights know what to do with a shell, demonstrated with his week-long OCaml port of Microsoft Orleans as a unikernel, Spaceleans; it reached the Hacker News front page at 151 points and 67 comments on 2026-10-10, as of 2026-10-11), before "if your team is too busy doing their 'normal job' to experiment with AI, you're preparing them to be replaced" ([2026-10-09](https://ghuntley.com/replaced/), a people-manager essay: adopt-or-be-replaced framed as a management duty, with a vitality-curve ranking proposal, an unacceptable-acceptable-ideal hiring rubric for AI fluency, and the claim that two years of self-investment now separates candidates in days), before "--help on your CLI is all you need for LLM context until you don't." (2026-10-09, at ghuntley.com/tier/), which sorts developer-tooling companies into an S tier already inside the model weights and an F tier that is not, and tells the F tier to optimize a CLI's --help text, automate measuring whether a model can walk the help verbs, and do ASEO instead of shipping skill packs or MCP servers, before "to Kodak yourself out of business" (2026-10-08), which reads JetBrains's first recorded net loss as proof that domain expertise becomes the blind spot (his own 2025 IDEs-are-dead call made good, with the lesson generalized to labs that believe better models will solve verification), and "the world hasn't figured out yet that you can literally just fix everything with a Nix overlay" (2026-10-07), which argues Nix overlays and NixOS tests as the single source of truth for agent environments, including developing on NixOS with sudo granted to his agents because the system is rollback-safe and a public nix-demo repository that patches force-push out of git for agent sandboxes, following "an application in lisp you grow by talking to it" (2026-10-05), arguing that programming languages will converge on something not yet defined and demonstrating an application grown through conversation with agents rather than assembled, two essays in one day on 2026-10-02, "software doesn't need to be readable anymore. it needs to be explainable." and "the craft has been commoditized, but access has not", the September 2026 recap of his May 2026 AI Engineer Singapore talk ("the eighteen-month recap", posted 2026-09-27), and "engineer away the slop" (July 2026), after monthly-or-better output through the prior year, including "everything is a ralph loop" (2026-01-17) and "Software development now costs less than the wage of a minimum wage worker" (2026-02-27). The October pulse then stopped: the homepage still led with "patch the planet" on 2026-11-07, so no new essays appeared in the seventeen days after 2026-10-21.
The 2026-12-14 agony-box essay follows the 2026-11-11 talk, so the October burst sat between two quiet stretches, three and four weeks long (homepage fetched this run).
The readable essay extends his loop thesis to the artifact itself: a codebase no longer needs to be optimized for humans to read cold, only for a model to explain on demand, with type systems as the verification back pressure that lets cheaper models keep the loop closed.
He has been building The Weaving Loom (source on his GitHub), which he calls infrastructure for evolutionary software, and he reports running it under autonomous system-verification loops.
The repository was renamed to Overalls in October 2026 and the platform enters research preview on 2026-11-03; see the [Overalls](../../sandboxing/overalls/index.md) note.
Role: his August 2025 workshop post states he was tech lead for developer productivity at Canva before joining Sourcegraph to work on the Amp agent, and his disclosures page commits to no sponsored content, but the site names no current employer as of 2026-09-24; his 2026-12-14 essay names a current engagement, saying he has spent the last five months working under Antithesis CEO Will Wilson.
Reception is real but Hacker News undercounts it: an Algolia search returns 60 hits for "ghuntley ralph", the Ralph essay was submitted to Hacker News seven times (best: 18 points), derivative tools like ralph-addons appeared as Show HN posts crediting him, and mainstream outlets (VentureBeat, The Register, both linked from his pages) covered the technique.

## Strengths

- He demonstrates techniques on himself at absurd scale, for example Ralph building the CURSED programming language in Rust while the language was absent from training data, which makes the method's ceiling concrete.
- The Ralph essay is a genuinely teachable playbook: context-window budgeting, deterministic stack allocation, tuning failure modes by adding "signs", and wiring static analyzers as back pressure.
- He is candid about the technique's edges: greenfield only, roughly 90 percent completion expected, "you will wake up to a broken codebase", and senior engineers remain mandatory.
- His economics writing extends the same observations into consequences, including the barbell split between model-first and legacy companies.
- The free "how to build a coding agent" workshop demystifies agents into 300 lines of Go, which is the fastest cure for tool-comparison anxiety I know.

## Cautions

- The maximalist claims ("software development is dead", development at $10.42/hour) are forecasts and personal game theory, not measurements, and he says as much only in passing.
- Ralph is deliberately wasteful, burning tokens on repeated context allocation, and he admits it "is deterministically bad in an undeterministic world", so quality depends entirely on the operator's tuning time.
- Prompts are tuned to specific model behaviors; he warns that copying his PROMPT.md verbatim will not reproduce his outcomes.
- Skeptics in the fetched threads dismiss the technique as "just a while loop", and one commenter flagged the essay's serial reposting on Hacker News, so calibrate the hype accordingly.

## Pricing

Free to read: the blog, essays, and the free "how to build a coding agent" workshop carry no paywall. He is an employed engineer (most recently Sourcegraph on the Amp agent) with nothing of his own for sale.

## Compared to

- [Simon Willison](../simon-willison/index.md): the steady documenter versus the maximalist demonstrator; read Willison when you need verified day-to-day facts, Huntley when you need someone to prove the ceiling is higher than your process assumes.
- [Steve Yegge](../steve-yegge/index.md): fellow maximalist and builder of the Gas Town orchestrator that Huntley explicitly benchmarks himself against; Yegge scales horizontally across many agents, Huntley deliberately stays monolithic, one loop in one repo.
- [Dex Horthy](../dex-horthy/index.md): both treat the context window as the scarce resource; Horthy gives you a principled framework for designing around it, Huntley gives you a one-line loop plus hard-won tuning folklore.

## Bottom line

**Recommended for engineers who want to push autonomous greenfield generation past the fear stage and learn loop, back pressure, and tuning as first-class skills.**
Not for teams seeking a vetted brownfield process, and not for readers who cannot separate a practitioner's marketing register from his technique.

## Top 5 recommended reading

- [Ralph Wiggum as a "software engineer"](https://ghuntley.com/ralph/) - the source essay for the technique, including the prompt stacks, back pressure rules, and his own greenfield-only caveat.
- [everything is a ralph loop](https://ghuntley.com/loop/) - the 2026-01 follow-up that turns Ralph from a trick into a general mindset and introduces The Weaving Loom.
- [how to build a coding agent: free workshop](https://ghuntley.com/agent/) - the demystification piece: an agent is 300 lines of code in a loop, with his Canva-to-Sourcegraph/Amp history included.
- [Software development now costs less than the wage of a minimum wage worker](https://ghuntley.com/real/) - his economic thesis and the clearest statement of the barbell-disruption argument.
- [now](https://ghuntley.com/now/) - his now page, the fastest way to see what he is building and where he is based this month.

## Changes

- 2026-09-24 - Created.
- 2026-09-29 - Newest-post check refreshed: the homepage now leads with "the eighteen-month recap: AI Engineer, Singapore, May 2026" (posted September 2026), after the July 2026 essay noted previously.
- 2026-10-02 - Newest-post check refreshed: two new essays on 2026-10-02 ("software doesn't need to be readable anymore. it needs to be explainable." and "the craft has been commoditized, but access has not") ended the slower pulse; both added to References.
- 2026-10-06 - Newest-post check refreshed again: "an application in lisp you grow by talking to it" (2026-10-05) makes three essays in four days, arguing applications are now grown through conversation with agents rather than assembled; added to Status and References (URL fetched this run).
- 2026-10-08 - Two more essays, making five in October's first eight days: "the world hasn't figured out yet that you can literally just fix everything with a Nix overlay" (2026-10-07, Nix overlays and NixOS tests as agent-environment single source of truth, with the nix-demo repo patching force-push out of git for agents) and "to Kodak yourself out of business" (2026-10-08, JetBrains's first recorded net loss as the domain-blindness lesson); both added to Status and References (URLs fetched this run).
- 2026-10-10 - Two more essays on 2026-10-09, making seven in the month's first nine days: "--help on your CLI is all you need for LLM context until you don't." (ghuntley.com/tier/, the S-tier-in-the-weights/ASEO playbook, recorded here after the prior run died before writing its bullet) and "if your team is too busy doing their 'normal job' to experiment with AI, you're preparing them to be replaced" (ghuntley.com/replaced/, the people-manager essay with the AI-fluency hiring rubric), which now leads the homepage; both added to Status and References (URLs fetched this run).
- 2026-10-11 - An eighth October essay: "unikernels were hard. key word: were." (2026-10-11), the Justin Cormack conversation write-up (agents remove the friction that made unikernels hard, the operating system is design debt, and Spaceleans, his week-long OCaml port of Orleans, is the demonstration), which now leads the homepage and drew a 151-point front-page Hacker News thread on 2026-10-10; added to Status and References (URLs fetched this run).
- 2026-10-13 - A ninth October essay: "nobody should type code by hand anymore. here's what's left." (2026-10-13), the write-up of his four-part conversation on Josh Wulf's Agentic Engineering show (the models stopped being the constraint, what is left is vision, verification, and agency, skill packs deleted in favor of whole-system tests), now leading the homepage; added to Status and References (URLs fetched this run).
- 2026-10-15 - A tenth October essay: "a new model for open source: closed to pull requests, open to remix." (2026-10-15, the Remix Model: pull requests disabled on his released code, discussions open, ideas re-applied as Nix overlays instead of patches on maintainer time), now leading the homepage; added to Status and References (URLs fetched this run).
- 2026-10-21 - Recorded The Weaving Loom repository's rename to Overalls (research preview 2026-11-03) with the link to the new sandboxing note.
- 2026-10-29 - Four more October essays after the Remix one: "patch the planet" (2026-10-21, the eMudhra fleet patch with an agent-scheduled back-out), "pooling OpenAI subscriptions and bypassing regional inference capacity limits", the State of Agentic Coding #11 conversation with Armin Ronacher and Ben Vinegar, and "revisiting some of my priors about openclaw", bringing the October count to fourteen between October 2 and 21; homepage and the patch essay fetched this run; added the Pricing section the note format mandates.
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched and all live; no new essays between "patch the planet" (2026-10-21) and 2026-11-07, so the pause is recorded in Status (homepage fetched this run).
- 2026-11-22 - Rotation re-verification: the pause ended, "the answer to ai is engineering" (2026-11-11, the AI DevCon New York talk write-up) now leads the homepage; added to Status and References (URL fetched this run), every other cited URL re-fetched and live.
- 2026-12-10 - Rotation re-verification, every cited URL re-fetched and live: no new essay since "the answer to ai is engineering" (2026-11-11), a month quiet now, recorded in Status (homepage fetched this run).
- 2026-12-18 - Rotation re-verification, every cited URL re-fetched and live: "automatically verifying software via loops of agony" (2026-12-14, the Dune agony-box essay on automatically verifying AI-generated software, with the five-months-under-Antithesis note) leads the homepage and ends the second quiet stretch; added to Status and References (URL fetched this run).
- 2026-12-27 - Rotation re-verification, every cited URL re-fetched and live: no new essay since "automatically verifying software via loops of agony" (2026-12-14), which still leads the homepage after thirteen quiet days, so the second quiet stretch continues (homepage fetched this run).

## See also

- [Simon Willison](../simon-willison/index.md) - the counterweight chronicler who tests and documents what Huntley demonstrates at scale
- [Steve Yegge](../steve-yegge/index.md) - the other maximalist, whose Gas Town orchestration thesis Huntley answers with a monolithic loop
- [Claude Code](../../harnesses/claude-code/index.md) - the harness the canonical Ralph one-liner pipes PROMPT.md into
- [Amp](../../harnesses/amp/index.md) - the Sourcegraph agent he helped build and used for the publicized $297 contract run
- [The software factory](../../software-factory/_index.md) - the category his loom experiments push toward, five tools that own the loop end to end

## References

- https://ghuntley.com/ralph/ - the Ralph technique essay: the bash loop, prompt discipline, CURSED, and his own usage limits
- https://ghuntley.com/loop/ - the 2026-01 mindset essay and The Weaving Loom announcement
- https://ghuntley.com/agent/ - the free workshop post grounding his model taxonomy and his Sourcegraph/Amp role statement
- https://ghuntley.com/real/ - the economics essay grounding the minimum-wage and barbell-split claims
- https://ghuntley.com/ - the homepage grounding posting cadence through July 2026
- https://ghuntley.com/now/ - the now page grounding location and current focus
- https://ghuntley.com/disclosures/ - his no-sponsored-content commitment
- https://hn.algolia.com/api/v1/search?query=ghuntley%20ralph&hitsPerPage=8 - third-party footprint: 60 hits, derivative tooling, and the "artificial stupidity x infinite persistence" shorthand in 2026 threads
- https://hn.algolia.com/api/v1/items/46466538 - thread evidence including the serial-repost criticism of the Ralph essay
- https://ghuntley.com/readable/ - the 2026-10-02 essay arguing artifacts need to be explainable by a model rather than readable by humans, with types as back pressure
- https://ghuntley.com/access/ - the 2026-10-02 essay on the craft being commoditized while access has not
- https://ghuntley.com/lisp/ - the 2026-10-05 essay demonstrating an application in Lisp grown through conversation with agents, and the argument that languages will converge on something not yet defined
- https://ghuntley.com/nix/ - the 2026-10-07 essay on Nix overlays and NixOS tests as the single source of truth for agent environments, with sudo-in-loops and the nix-demo repo
- https://ghuntley.com/kodak/ - the 2026-10-08 essay reading JetBrains's first recorded net loss as the domain-expertise-blindness lesson, generalized to the labs
- https://ghuntley.com/tier/ - the 2026-10-09 essay sorting developer-tooling companies into the S tier inside the model weights and an F tier told to optimize --help text and ASEO
- https://ghuntley.com/replaced/ - the 2026-10-09 essay directing people managers to carve out AI-experimentation time, rank on a vitality curve, and hire against his AI-fluency rubric
- https://ghuntley.com/unikernels/ - the 2026-10-11 essay on unikernels coming back because agents port the missing libraries, with the OS-as-design-debt argument and the Spaceleans OCaml/Orleans unikernel
- https://ghuntley.com/agency/ - the 2026-10-13 essay writing up his four-part Agentic Engineering conversation with Josh Wulf: the models stopped being the constraint, what is left is vision, verification, and agency, and delete your skill packs
- https://ghuntley.com/remix/ - the 2026-10-15 Remix Model essay: pull requests disabled on his released code, ideas re-applied as Nix overlays, no maintainer obligation to review or integrate
- https://ghuntley.com/patch/ - the 2026-10-21 patch-the-planet essay: the eMudhra CA compromise patched fleet-wide with a Nix overlay plus one agent prompt, and the AGENTS.md reminder that schedules the back-out
- https://ghuntley.com/answer/ - the 2026-11-11 "the answer to ai is engineering" essay, the AI DevCon New York talk: security take-off, rebuilding libraries instead of importing them, and the Nix-overlay world patch
- https://ghuntley.com/agony/ - the 2026-12-14 agony-box essay on automatically verifying AI-generated software, with the Antithesis engagement note
- https://hn.algolia.com/api/v1/search?tags=story&numericFilters=created_at_i%3E1791590400,points%3E80&hitsPerPage=30 - the Hacker News record for October 10 to 11, 2026, grounding the unikernels essay's 151-point front-page thread (as of 2026-10-11)
