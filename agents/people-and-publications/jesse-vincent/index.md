---
title: Jesse Vincent
created: 2026-09-24
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, people, publications, coding-agents, agentic-engineering, skills, tdd]
readability: 3
audience_notes: >
  Engineers who want a tested daily coding-agent workflow rather than another hot take, and who wonder where the Superpowers skill suite came from.
  Assumes you know what a git worktree, red/green TDD, and a coding-agent skill are.
---

Jesse Vincent (obra) is a programmer with an open-source track record long enough to predate this blog (Request Tracker, Perl 5 pumpkins, K-9 Mail, Keyboardio) who now documents a sustained personal coding-agent practice at blog.fsck.com and builds Superpowers at Prime Radiant.

**He is the practitioner who turned agentic coding from loose prompts into a codified, eval-measured methodology you can install today; the price of that discipline is tokens, speed, and a strong-opinions workflow that not every codebase or culture will accept.**

## What it is

A long-running personal blog (546 posts as of 2026-10-25) where he publishes point-in-time writeups of how he works with agents, plus Superpowers, an MIT-licensed skill suite (295.8k stars, 26.4k forks, 683 commits as of 2026-10-06) that packages his brainstorm, plan, worktree, subagent-driven development, TDD, and two-axis code review loop as mandatory workflows for 16 coding-agent harnesses.
Wikipedia credits him with publishing the Architect/Implementer pattern and a SKILL.md-formatted skills approach about a week before Anthropic shipped its native skills framework.
He is founder and CEO of Prime Radiant, the applied research lab behind Superpowers, which sells commercial support around it and maintains a public eval suite.

## Status

Very active and shipping on a cadence: Superpowers 6.4 landed 2026-09-21 (adding Meta Muse, OpenCode 2.0, and Qwen Code support), a Birds-of-a-Feather on agentic engineering with Simon Willison was announced 2026-09-22 for San Francisco, and recent months brought a vibe-coded C compiler that builds SQLite (2026-08-21), Superpowers 6 (2026-06-15, 50 percent faster and 60 percent cheaper by their evals), a hiring post (2026-06-12), and 5.1.0 (2026-05-04).
His writeups say users' most common lament is that Superpowers burns many tokens and takes longer than going without it, and 6.4 concedes that bare-metal builds are faster and cheaper while arguing they are significantly buggier per his eval suite.
A 2026-09-29 writeup, "I asked muse to tell me about updates to its skills", opens a new front: he is spelunking the Muse agent (muse.ai), finds it well put together and especially good at web browsing, and now publishes obra/muse-skills, a public repo where a scheduled job on a Hatch container snapshots Muse's shipped skill collection daily.
The newest post, "A quick trip to the uncanny valley" (2026-10-02), opens yet another: Prime Radiant is building Sen, an "agentic" colleague platform that is not an agent on behalf of one human, and the post counts about 550 publicly shipped coding agents at alltheagents.org.
"Today at work" (2026-10-05) continues the Sen thread from the inside, a first-person account of managing AI colleagues after one merged to main a little too quickly against his review advice.
The anniversary post, "What a year" ([2026-10-09](https://blog.fsck.com/2026/10/09/what-a-year/), the one-year anniversary of his last hand-written line of code), releases Superpowers 7.0 with a rebuilt brainstorming experience, and reports the suite approaching 300,000 GitHub stars (12th most-starred project on GitHub, per that post), the number-one third-party Claude Code plugin with over 1.1 million installs, and 50 million clones every two weeks from 1.95 million unique IPs, all as of that post; his takeaway holds that process management still beats unsupervised models even as harnesses improved.
The newest post since, "Picks and Shovels" ([2026-10-11](https://blog.fsck.com/2026/10/11/picks-and-shovels/), fetched this run), is the practice as a toy: he gave Claude Opus 5.5 full autonomy to build a browser game about the AI industry for picksandshovels.org from a short prompt he publishes in full, with the result open at obra/picksandshovels.
The 7.0 line kept shipping through patch releases v7.0.1 (2026-10-21) and v7.0.2 (2026-11-03), and v7.1.0 (2026-12-12) is now the newest tagged release: brainstorming gains a shorter path for small changes (the whole fix shown in one message for approval, and fewer obvious questions in opening replies per their Claude Code tests), the agent starts a new branch when a plan runs from main, and it asks before removing a worktree with uncommitted files, with repo commits through 2026-12-25 (releases and commits fetched this run), and the blog resumed after a five-week quiet stretch with "The Toolsmith" (2026-11-17), which frames his career, from Request Tracker and Perl 5 through Keyboardio and Superpowers, as Brooks's Surgical Team toolsmith, the builder of bespoke tooling that keeps the chief programmer and copilot on mission.
Two December posts followed: "Edition - A new feed reader" ([2026-12-04](https://blog.fsck.com/2026/12/04/edition/), fetched this run), where he shipped Edition, a feed reader that clusters coverage by the event or company it is about, built by explaining what he wanted to his agents, and "So which model should I use for what?" ([2026-12-09](https://blog.fsck.com/2026/12/09/model-capabilities/), fetched this run), the anti-lock-in case for agents that work across providers, pointing at Prime Radiant's model-capabilities page as the way to tell an agent which model to pick for which subagent.
The newest post since, "The Mentor" ([2026-12-16](https://blog.fsck.com/2026/12/16/the-mentor/), fetched this run), revives his year-old idea of one model uplifting another when it gets stuck (the original /ask-opus variant failed), with a new mentoring variant that now works.
Third-party pull is visible: HN threads recommend Superpowers as the fix for bad agent experiences, Willison cites it as the reference implementation of TDD-with-agents, OpenAI's Codex announcements were read as bundling it, and orchestration stacks like metaswarm declare it, alongside Yegge's beads, an essential foundation.

## Strengths

- The workflow is specific and copyable: Socratic brainstorming, plans written for "an engineer with zero context and questionable taste", isolated worktrees, fresh subagents per task with review after each, and reviews checked on spec compliance and quality separately.
- He measures his own system instead of asserting it: the public superpowers-evals repo and the 6.0/6.4 posts report speed, cost, and bug deltas across harnesses and models.
- He reports failures, not just wins, from the session that tried to delete his tests to the goal loop that stopped early on the compiler project, which makes the writeups unusually trustworthy.
- His blog doubles as a skills-engineering manual: pressure-testing skills against subagents, Cialdini-style persuasion principles as reliability levers, and skills mined from his own conversation history.
- The ecosystem compounds around him, so adopting the suite buys you a community and a lineage (superpowers-rails, metaswarm) rather than a lone repo.

## Cautions

- Cost and speed are the known tax; if your budget cannot absorb subagent-driven development's overhead, his own release notes tell you bare metal wins on both axes.
- The methodology is mandatory by design (skills "must" be used, TDD enforced, code written before tests gets deleted), which reads as rigidity if your context is a legacy codebase or a non-TDD culture.
- Behavior shifts with every frontier model release, and his posts are explicitly point-in-time snapshots, so six-month-old methodology posts need re-verification before you copy them.
- The visual companion feature phones home version telemetry by default via Prime Radiant's site, with an opt-out environment variable, which is disclosed but worth knowing.

## Pricing

The blog and the Superpowers skill suite are free, with Superpowers MIT-licensed; Prime Radiant sells commercial support around the suite and publishes no prices for it.

## Compared to

- [Simon Willison](../simon-willison/index.md): Willison surveys the whole landscape daily and Vincent systematizes one practice deeply, and the two co-host the October 2026 agentic-engineering BoF in San Francisco; read Willison for breadth, Vincent for a runnable process.
- [Thorsten Ball](../thorsten-ball/index.md): both write first-person practitioner notes, but Ball works at the harness-building layer while Vincent works at the methodology layer on top of harnesses like the ones Ball builds.
- [Steve Yegge](../steve-yegge/index.md): Yegge's beads tracker and Gas Town orchestration thesis sit above Vincent's skills layer, and real stacks (metaswarm) combine the two; choose Vincent for disciplined task execution, Yegge for tracking and multi-agent orchestration.

## Bottom line

**Recommended for engineers who want a tested, opinionated agentic workflow they can install today, and for anyone designing agent skills, since his posts are the best public record of how to engineer them.**
Not for token-budget-tight users, TDD-averse codebases, or readers who want minimal process between idea and diff.

## Top 5 recommended reading

- [How I'm using coding agents in September, 2025](https://blog.fsck.com/2025/10/05/how-im-using-coding-agents-in-september-2025/) - the foundational methodology post: worktrees, brainstorming, architect/implementer sessions, and taming CodeRabbit reviews.
- [Superpowers: How I'm using coding agents in October 2025](https://blog.fsck.com/2025/10/09/superpowers/) - the release announcement that turns the methodology into installable skills, including his skill-testing approach.
- [Superpowers 6](https://blog.fsck.com/2026/06/15/Superpowers-6/) - the optimization story: a model-driven autoresearch loop, published eval numbers, and candor about the token-cost complaint.
- [Superpowers 6.4](https://blog.fsck.com/2026/09/21/superpowers-6.4/) - the current state: 16-harness support, the bare-metal comparison he concedes, and the new diagnosing-superpowers skill.
- [I vibe-coded a C compiler that can build SQLite](https://blog.fsck.com/2026/08/21/i-vibe-coded-a-c-compiler/) - his autonomous long-horizon experiment (Evener plus GLM 5.2, 21 hours) showing what his loops attempt when goal-driven.

## Changes

- 2026-09-24 - Created.
- 2026-10-02 - Added his 2026-09-29 post "I asked muse to tell me about updates to its skills" and the obra/muse-skills repo it publishes to Status and References.
- 2026-10-03 - Added his 2026-10-02 post "A quick trip to the uncanny valley" (Prime Radiant's Sen agentic-colleague platform and the ~550-agent census at alltheagents.org) to Status and References; both URLs fetched this run.
- 2026-10-06 - Added his 2026-10-05 post "Today at work", a day-in-the-life account of managing Sen colleagues after one merged to main a little too quickly, to Status and References (URL fetched this run); blog count refreshed to 544 and Superpowers stars to 295.8k as of 2026-10-06.
- 2026-10-10 - Added his 2026-10-09 anniversary post "What a year" (Superpowers 7.0's rebuilt brainstorming experience, plus the approaching-300k-stars, 1.1M-installs, and 50M-clones-per-fortnight claims) to Status and References (URL and blog homepage fetched this run); blog count refreshed to 545.
- 2026-10-25 - Added his 2026-10-11 post "Picks and Shovels" (the Claude Opus 5.5 full-autonomy game build for picksandshovels.org) to Status and References (URL fetched this run); blog count refreshed to 546.
- 2026-10-29 - Homepage check found no post newer than the 2026-10-11 "Picks and Shovels" (fetched this run); added the Pricing section the note format mandates.
- 2026-11-08 - Rotation re-verification, every cited URL re-fetched (the two GitHub HTML pages return 504 from this environment, both verified live via the GitHub API the same run): no blog post newer than the 2026-10-11 "Picks and Shovels", and the Superpowers 7.0 patch train recorded in Status (v7.0.1 on 2026-10-21, v7.0.2 on 2026-11-03, per the repo's releases fetched this run).
- 2026-11-29 - Rotation re-verification, every cited URL re-fetched (the two Wikipedia pages returned 429 rate limits on every retry this run, last verified live 2026-11-08): added his 2026-11-17 post "The Toolsmith", the Brooks Surgical-Team framing of his career from Request Tracker through Superpowers, to Status and References; the repo keeps commits through 2026-11-28 with no tagged release after v7.0.2 (fetched this run).
- 2026-12-12 - Rotation re-verification, every cited URL re-fetched live (the two Wikipedia pages included, both 200 on solo retry after the batch's 429s): added his two December posts, "Edition - A new feed reader" (2026-12-04, the agent-built event-clustering feed reader) and "So which model should I use for what?" (2026-12-09, the anti-lock-in case and Prime Radiant's model-capabilities page), to Status and References, and recorded v7.1.0 (2026-12-12) as the newest tagged release with repo commits through 2026-12-12 (releases fetched this run).
- 2026-12-20 - Rotation re-verification, every cited URL re-fetched live: added his 2026-12-16 post "The Mentor", the revived one-model-uplifts-another mentoring loop, to Status and References (URL fetched this run); no tagged release after v7.1.0 with repo commits through 2026-12-18 (releases and commits fetched this run).
- 2026-12-28 - Rotation re-verification, every cited URL re-fetched live (the two Wikipedia pages included, both 200 on this run's retry after earlier 429s): no post newer than "The Mentor" (2026-12-16), no tagged release after v7.1.0, and repo commits through 2026-12-25 (releases and commits fetched this run).

## See also

- [Simon Willison](../simon-willison/index.md) - his co-host for the agentic-engineering BoF and the chronicler who cross-references Vincent's practice
- [Steve Yegge](../steve-yegge/index.md) - the tracking-and-orchestration layer (beads, Gas Town) that Vincent-style skill stacks are built on
- [Beads](../../task-management/beads/index.md) - Yegge's git-native tracker that metaswarm-style stacks pair with Superpowers
- [Anthropic Agent Skills](../../skills/anthropic-agent-skills/index.md) - the native skills framework that his SKILL.md experiments preceded by about a week
- [Claude Code](../../harnesses/claude-code/index.md) - the harness where Superpowers was born and remains installed via the official plugin marketplace

## References

- https://blog.fsck.com/ - the blog homepage: cadence, recent posts, 545-post archive, and the Prime Radiant/Best Practical/Keyboardio work links
- https://blog.fsck.com/2025/10/05/how-im-using-coding-agents-in-september-2025/ - the September 2025 methodology writeup
- https://blog.fsck.com/2025/10/09/superpowers/ - the Superpowers release announcement and skills philosophy
- https://blog.fsck.com/2026/06/15/Superpowers-6/ - the Superpowers 6 release: eval-driven 50/60 percent improvements and the token-cost admission
- https://blog.fsck.com/2026/09/21/superpowers-6.4/ - the 6.4 release: new harness support, bare-metal comparison, diagnosing-superpowers skill
- https://blog.fsck.com/2026/10/09/what-a-year/ - the one-year anniversary post: Superpowers 7.0, the rebuilt brainstorming flow, and the star, install, and clone figures (as of 2026-10-09)
- https://blog.fsck.com/2026/08/21/i-vibe-coded-a-c-compiler/ - the autonomous C-compiler experiment grounding his long-horizon loop practice
- https://github.com/obra/superpowers - the repo: MIT license, 295.1k stars and 26.4k forks as of 2026-10-04, 683 commits, 16 documented harness installs, commercial support, and telemetry disclosure
- https://github.com/obra/superpowers/releases - the release history grounding the 7.x train: v7.0.0 (2026-10-10), v7.0.1 (2026-10-21), v7.0.2 (2026-11-03), and v7.1.0 (2026-12-12, the small-change brainstorming path and the worktree guardrails), no tagged release after v7.1.0 and commits through 2026-12-25, verified via the GitHub API this run
- https://blog.fsck.com/2026/12/04/edition/ - the 2026-12-04 post introducing Edition, the agent-built feed reader that clusters coverage by event (fetched this run)
- https://blog.fsck.com/2026/12/09/model-capabilities/ - the 2026-12-09 post on telling agents which model to pick for which subagent across providers, pointing at Prime Radiant's model-capabilities page (fetched this run)
- https://en.wikipedia.org/wiki/Jesse_Vincent - biography: RT, Best Practical, Perl roles, K-9 Mail, Keyboardio, Prime Radiant CEO, and the SKILL.md-before-Anthropic timeline
- https://hn.algolia.com/api/v1/search?query=jesse%20vincent%20superpowers&hitsPerPage=8 - third-party reception: HN recommendations, the Superpowers 6 thread, metaswarm's reliance on it, and Willison citing it as the TDD reference
- https://blog.fsck.com/2026/09/29/I-asked-muse-to-tell-me-about-updates-to-its-skills/ - the 2026-09-29 post on exploring the Muse agent and automating daily skill snapshots
- https://github.com/obra/muse-skills - the public repo his scheduled job populates with Muse's daily skill-collection state
- https://blog.fsck.com/2026/10/02/a-quick-trip-to-the-uncanny-valley/ - the 2026-10-02 post introducing Prime Radiant's Sen platform and the alltheagents.org census
- https://blog.fsck.com/2026/10/05/today-at-work/ - the 2026-10-05 post on managing AI colleagues after a too-quick merge to main
- https://blog.fsck.com/2026/10/11/picks-and-shovels/ - the 2026-10-11 post on the picksandshovels.org game Claude Opus 5.5 built under full autonomy, with his prompt published in full
- https://blog.fsck.com/2026/11/17/toolsmith/ - the 2026-11-17 post framing his career as Brooks's Surgical Team toolsmith role (fetched this run)
- https://blog.fsck.com/2026/12/16/the-mentor/ - the 2026-12-16 post reviving his one-model-uplifts-another mentoring loop (fetched this run)
