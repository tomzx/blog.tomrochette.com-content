---
title: DeepAnalyze
created: 2026-10-10
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, automated-research, agentic-llm, data-science, open-source]
readability: 3
audience_notes: >
  Engineers choosing an autonomous data-analysis loop and researchers comparing trained agentic models against prompted harnesses.
  Assumes you know what an 8B open-weights model and a code sandbox are.
---

DeepAnalyze is Renmin University of China and Tsinghua's MIT-licensed 8B-parameter agentic LLM, trained to run the data-science research loop end to end, from raw files to an analyst-grade report, with no harness beyond a code sandbox.

**DeepAnalyze is this category's first member whose loop is carried by a trained model rather than a prompted harness: the plan, act, and self-reflect structure is learned in the weights, which makes it the cheapest loop here to run and the only one with no external verifier anywhere in it.**

## What it is

DeepAnalyze-8B, released October 21, 2025 with a paper (arXiv 2510.16872, online October 19), open weights, code, and a 500,000-example instruction dataset (DataScience-Instruct-500K).
Training uses a curriculum-based agentic paradigm that mimics a data scientist's learning trajectory, with training trajectories synthesized from data sources, so the model learns to question, prepare, analyze, model, visualize, and report without workflow code.
Given structured data (databases, CSV, Excel), semi-structured files (JSON, XML, YAML), or unstructured text, it runs open-ended data research and produces analyst-grade reports.
Deployment is `vllm serve DeepAnalyze-8B` plus a WebUI or a Docker-sandboxed WebUI v2, with a hosted API available through HeyWhale key applications.
The authors are Shaolei Zhang, Ju Fan, Meihao Fan, Guoliang Li, and Xiaoyong Du (Renmin University of China with Tsinghua), and the ecosystem has widened: DA-Studio, the system behind WebUI v2, was accepted to the VLDB 2026 demonstration track, CoDA-Bench evaluates code agents on data-intensive analytical tasks, DeepPrep extends the loop to data preparation, EvoOntology adds a self-evolving ontology layer, and SkillAdam packages the lab's skill-improvement loop as a plugin for Codex, Claude Code, Cursor Agent, and GitHub Copilot.
It served as the official agent for the 2026 China Collegiate Computer Design Contest's Big Data track.

## Status

Active: 4,714 stars as of 2026-10-15, 746 forks, created 2025-10-11, last push 2026-11-02 (a merged README overhaul, PR #131: the project promotes DeepAnalyze.net and its sponsors, restores the original promotional video, 1080p at 60 fps in the commit's title, and swaps an unavailable CLI video for usage examples), as of 2026-11-11.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ruc-datalab/DeepAnalyze&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ruc-datalab/DeepAnalyze&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ruc-datalab/DeepAnalyze&type=date&legend=top-left" />
</picture>

**The usage footprint is far thinner than the star count: the Hugging Face weights show 223 trailing-month downloads and 90 likes as of 2026-12-22 (211 in mid-October, then 144 in late October, 239 on November 21, 179 on December 7, and 186 on December 14, as the window rolled), and a Hacker News story search returns zero stories, so adoption runs through the Chinese data-science community (PaperWeekly, WeChat, the collegiate contest) rather than the Western harness ecosystem.**

## Strengths

- The full loop is open and reproducible: weights, code, and training data, at a size one GPU serves.
- The paper claims it outperforms workflow-based agents built on the most advanced proprietary LLMs at data tasks.
- The ecosystem compounds beyond one repo: a benchmark (CoDA-Bench), a preparation companion (DeepPrep), a VLDB-accepted serving system (DA-Studio), and an ontology layer (EvoOntology).
- Deployment is genuinely self-hosted: vllm on your own GPU, sandboxed execution, no external service required.

## Cautions

- The headline claim is self-reported in the paper's own evaluation, and no independent replication surfaced in this run's searches.
- A single 8B model plans, executes, and judges its own work inside the sandbox, so there is no external verifier anywhere in the loop.
- The project homepage is one template page, thin for a project of the claimed importance: its title, five authors, and links were filled in at the December 7, 2026 read, where the October 25 read found the placeholders unfilled.
- 4,714 stars against 223 trailing-month model downloads (as of 2026-12-22) and zero Hacker News stories says the stars measure attention, not usage.

## Pricing

Free and open source: MIT-licensed code, open weights on Hugging Face, and no paid tier, so pricing does not apply.
Costs are your own GPU, or a HeyWhale-hosted API key, which is granted by application with no public prices on the fetched pages.

## Compared to

- [GPT Researcher](../gpt-researcher/index.md): the prompted web-research loop that cites the open web; DeepAnalyze is data-grounded and carried by a trained model.
- [Karpathy Autoresearch](../karpathy-autoresearch/index.md): the keep-or-revert ancestor whose judge is a measured loss; DeepAnalyze's judge is itself.
- [OpenResearch](../openresearch/index.md): the workspace that turns prompted coding agents into researchers; DeepAnalyze collapses the loop into one model you can fine-tune.

## Bottom line

**Recommended for teams that want a self-hosted data-analysis agent they can fine-tune, and for researchers studying learned agentic loops against prompted ones.**
Not for audit-sensitive analysis: the loop's only judge is the model that wrote the analysis.

## Changes

- 2026-10-10 - Created.
- 2026-10-25 - Rotation re-verification: refreshed the Hugging Face usage footprint (144 trailing-month downloads, down from 211, with likes steady at 93), harmonized the star figure in the cautions line with the status baseline, and added SkillAdam to the ecosystem list; every cited URL re-fetched, all live.
- 2026-10-26 - Corrected the star-history chart markup (the light-theme source carried the dark-theme parameter; it now points at the default chart).
- 2026-11-11 - Rotation re-verification: refreshed the Hugging Face usage footprint (239 trailing-month downloads with the window rolled, likes steady at 93), re-fetched every cited URL with all live, and re-confirmed the repository quiet since the November 2 README overhaul.
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched with all live, the repository still quiet since the November 2 README overhaul, and the Hugging Face usage footprint re-read flat (239 trailing-month downloads, 93 likes), recorded at its fresh fetch date per the flat-reading rule.
- 2026-12-07 - Rotation re-verification: every cited URL re-fetched and live, the repository still quiet since the November 2 README overhaul, the Hugging Face usage footprint re-read at 179 trailing-month downloads and 90 likes (from 239 and 93), and the homepage caution corrected, since the page now carries its title, authors, and links filled in.
- 2026-12-07 - Flag settled: the Status line's video wording now names the November 2 commit title it paraphrases (PR #131's one-line README diff swaps the hosted video asset link), and that commit joined the References.
- 2026-12-14 - Rotation re-verification: every cited URL re-fetched and live, the repository still quiet since the November 2 README overhaul, the Hugging Face usage footprint re-read at 186 trailing-month downloads and 90 likes, and the homepage caution still holding (title, five authors, and links filled in).
- 2026-12-22 - Rotation re-verification: every cited URL re-fetched and live, the repository still quiet since the November 2 README overhaul, and the Hugging Face usage footprint re-read at 223 trailing-month downloads and 90 likes (from 186 and 90 on December 14), recorded at its fresh fetch date.

- 2026-12-29 - Rotation re-verification: every cited URL re-fetched and live, the repository still quiet since the November 2 README overhaul.

## See also

- [Karpathy Autoresearch](../karpathy-autoresearch/index.md) - the measured-judge ancestor of the loop family
- [GPT Researcher](../gpt-researcher/index.md) - the prompted research-report baseline
- [OpenResearch](../openresearch/index.md) - the workspace implementation of the loop on your own agents
- [Automated Research Feature Matrix](../automated-research-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/ruc-datalab/DeepAnalyze - repository, README, task surface, deployment paths, and the ecosystem news timeline (fetched 200, 2026-10-25)
- https://api.github.com/repos/ruc-datalab/DeepAnalyze - stars, forks, created and pushed dates, and the MIT license for the as-of status (fetched 200, 2026-10-25)
- https://api.github.com/repos/ruc-datalab/DeepAnalyze/commits/1768ba9bd633338b5ff4966a47580ca566c81a3a - the November 2 commit titled "docs: restore original 1080p 60fps promotional video", inside PR #131, whose one-line README diff swaps the hosted video asset link (fetched 200 through the authenticated API, 2026-12-07)
- https://arxiv.org/abs/2510.16872 - the paper: title, authors, October 19 2025 online date, curriculum-based agentic training, and the frontier-workflow-agents comparison claim (fetched 200, 2026-10-25)
- https://huggingface.co/RUC-DataLab/DeepAnalyze-8B - the open weights page, 144 downloads last month (fetched 200, 2026-10-25)
- https://huggingface.co/api/models/RUC-DataLab/DeepAnalyze-8B - the trailing-month downloads and likes usage footprint (223 downloads, 90 likes at the 2026-12-22 refresh, from 186 and 90 on 2026-12-14, 179 and 90 on 2026-12-07, 239 and 93 on 2026-11-21) (fetched 200, 2026-10-25, 2026-11-11, 2026-11-21, 2026-12-07, 2026-12-14 and 2026-12-22)
- https://ruc-deepanalyze.github.io/ - the project homepage: unfilled template placeholders at the October 25 read, the title, five authors, and links filled in at the December 7 read (fetched 200, 2026-10-25 and 2026-12-07)
- https://hn.algolia.com/api/v1/search?query=DeepAnalyze - the zero-story Hacker News footprint (fetched 200, 2026-10-25 and 2026-12-07)
