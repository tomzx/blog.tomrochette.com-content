---
title: Ollaya
created: 2026-10-06
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, hybrid-execution, structured-outputs, system-one-models, decision-models, local-inference, model-hub, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who want the Jev-style decision contract running locally across many open model families instead of one vendor's server.
  Assumes you have read this category's Jev note and know what a fitted temperature is.
---

Ollaya is an Apache-2.0 local runtime and model hub, built in the image of Ollama, that serves thirty open decision-model families behind a wire-identical replica of TypeSafe's Jev API.

**The decision-model wave just got its Ollama, and its verification discipline is the strongest the open side of this category has shown: every shipped model measured on the released runtime and checked answer by answer against its author's own code, with the raw data published.**

## What it is

One binary (a desktop app, a CLI, and a Docker image) for macOS, Windows, and Linux that exposes `/v1/systemone`, `/v1/decisions`, and `/v1/models` with TypeSafe's request and response formats, so the official TypeSafe Python SDK 0.7.1 runs unchanged against localhost.
The library spans thirty families as of 2026-11-05: encoder-based ones (laya, largha, nli, gliclass, von, decima, and Liquid AI's d1-omni) that answer in 10 to 20 milliseconds on a CPU, decoder-based ones (winnow, clef, kev, decider, nimble, jeb, jeeves, cygnet, snap, arbiter, the vLLM Semantic Router's decision, decision2, and d3 lines, Perplexity's pplx-decider, Liquid AI's d1, and Knowledgator's gliclass-v4 decoder-KV line) up to 27B, and Ollaya's own first-party lines (coba, Laya's network on Ettin encoders, and sura, Qwen3.5 decoders, both distilled from pplx-decider:flash).
Weights are pulled from each author's Hugging Face repository pinned to a commit and checked against sha256, never re-hosted.
It runs on ONNX Runtime over the CPU or an NVIDIA GPU (CUDA 13 or 12, Vulkan), with MLX on Apple silicon for laya and nli, and it is an independent project by Mert Cobanov, not affiliated with Ollama or TypeSafe.

## Status

**Active.**
Created 2026-09-23 and pushed 2026-12-18.
PRs still landing, the latest the #179 adapters-as-a-model-kind merge (2026-12-18).
Latest release v0.18.0, published 2026-10-25.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ollaya-dev/ollaya&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ollaya-dev/ollaya&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ollaya-dev/ollaya&type=date&legend=top-left" />
</picture>

## Strengths

- **Parity checking against the authors' code is the discipline this category needed: answers compared one by one against what each model's author ships, raw data included, rather than another self-graded accuracy table.**
- Weights pinned by commit and sha256 from the authors' own repositories, so the runtime cannot silently drift from what an author measured.
- Calibration is first-class: each model ships its author's fitted temperature, and a Modelfile refits it on your labelled data.
- The encoder families (nli, gliclass, laya) cover the millisecond, CPU-friendly slice that Ollama's decoder-only decision support ignores, and the TypeSafe-compatible surface means code written against the closed API moves without edits.

## Cautions

- **The accuracy and latency comparisons are self-run on two disclosed consumer machines, and the hosted-Jev comparison imports third-party benchmark numbers measured elsewhere, which the site itself says to read only as orders of magnitude.**
- Beta software with one named developer carrying it, so bus factor is one.
- The library mixes strong and weak models by design (its own table scores laya:en at 0.361 on typed decisions), so the runtime does not save you from model choice.
- API compatibility is to the published formats, not to the closed model: point the TypeSafe SDK at Ollaya and you get open-model quality, not Jev's.

## Pricing

Free and open: Apache-2.0 runtime, authors' weights under their own licenses, no metering on the local runtime.
A hosted Ollaya Cloud is the first hosted surface: the site's navigation carried an "Ollaya Cloud waitlist" entry from 2026-11-29, and by the 2026-12-19 re-fetch the redesigned home page's navigation leads with sign-in instead (the 2026-12-01 desktop sign-in batch's site side), still with no published price, quota, or terms, so there is nothing to record in a price history until it opens.
The cost today is your hardware and the model downloads.

## Compared to

- [Jev](../jev/index.md): the closed, hosted original Ollaya's API copies; choose Jev for frontier accuracy behind an SLA, Ollaya for local, private, unmetered decisions across thirty families.
- [Kev](../kev/index.md): a single-family server for the same contract; Ollaya is the multi-family hub that ships kev:9b among its models.
- Ollama 0.35: the incumbent runtime, which serves two decision-model families (Nimble and Tev1) as raw-softmax GGUF conversions; Ollaya covers more families with author calibration but loses the same-weights latency race.

## Bottom line

**Recommended for engineers who want the open decision-model wave behind one local API with its calibration intact, and for anyone auditing a checkpoint against its author's code.**
Not for anyone who needs a vendor SLA, hosted-Jev-class accuracy today, or a project with more than one maintainer.
The disagreeable claim I will defend: runtimes, not models, decide which open ecosystems survive, and Ollama proved it for LLMs, so every model author in this wave should treat Ollaya's defaults as their distribution channel whether they like it or not.

## Changes

- 2026-10-06 - Created from the entrant scan after the 2026-09-25 Show HN thread cleared the bar (618 points, 1.2k stars in ten days, and a parity-checked results page).
- 2026-10-06 - Corrected the age claim (created 2026-09-23, thirteen days old, not three weeks) and refreshed stars to 1,209.
- 2026-10-07 - Added the ollaya-dev/ollaya star history chart to the Status section.
- 2026-10-07 - Reworded two pre-existing "shapes" compounds to "formats" (the TypeSafe request and response formats, the published formats) to keep the banned-terms rule.
- 2026-10-08 - The library grew to nineteen families (decima, snap, and arbiter joining) and the results page moved to 31 models measured, 2,184 timed requests, a newest measurement of 2026-10-06, a third disclosed machine (M4 Pro Mac mini) beside the two desktops, and Ollaya 0.8.0; refreshed stars to 1,239.
- 2026-10-12 - Recorded the release train v0.9.0 through v0.12.1 (2026-10-02 to 10-09): Clef and a GGUF CPU fallback (0.9.0), Hugging Face mirror pulls and the DGX Spark CUDA pack (0.10.0), Decima's multilingual trio and Winnow 12B image reading (0.11.0), Vulkan-on-Windows GGUF (0.12.0), and the new Credence family (0.12.1), while the site's family count and results page still carry the 0.8.0-era state; refreshed stars to 1,298.
- 2026-10-13 - Recorded v0.13.0 (2026-10-13): Liquid AI's d1 family joined (a 3B LFM2.5-VL decision model with a vision variant, the library's first revenue-threshold license in the LFM Open License v1.0, and Ollaya's own parity-and-accuracy measurements), Decima's agent tag moved to 2.2, pulls can pin a manifest digest, and the CUDA idle-pause crash affecting ONNX decoders (kev, decider, decision, nimble, jeeves, clef) is fixed; the site's family count moved to twenty-one; refreshed stars to 1,301 and the pushed date to 2026-10-13.
- 2026-10-17 - Volatile re-verification after the 2026-10-14 and 10-17 pushes: recorded Ollaya Bench (bench.ollaya.dev, Edition 2026.10, 2026-10-14, on 0.13.0), the new measurement site superseding the 0.8.0-era results page (36 models, 14 tasks, 5,880 questions per model over HTTP, two disclosed devices, jeb:27b the leader at 67.8), and reworked the thesis and status around it; pushed date refreshed to 2026-10-17.
- 2026-10-20 - Volatile re-verification after the 2026-10-19/20 pushes: recorded v0.14.0 (2026-10-19, fp16 decoder tags and a model lifecycle), the library grown to twenty-three families with Perplexity's pplx-decider joining, and the human-labeled comparison re-based on Ollama 0.40.6 with pplx-decider:flash the new accuracy leader at 0.824 (Ollama's best 0.816) and the Nimble calibration gap now 5.1x (0.022 against 0.115); pushed date refreshed to 2026-10-20.
- 2026-10-22 - Volatile re-verification after the 2026-10-22 push: recorded v0.15.0 (2026-10-20, the Largha family, laya:typed-decisions and jeb in the typed-decisions scoreboard, a Libraries section on the TypeSafe page) and v0.16.0 (2026-10-21, AMD ROCm/HIP support on Linux with a ROCm pack in the release assets and install.sh --uninstall); the library now twenty-four families per the site; pushed date refreshed to 2026-10-22.
- 2026-10-24 - Volatile re-verification after the 2026-10-23/24 pushes: recorded v0.17.0 (2026-10-23, run-output alignment, the linux-amd64 release built on Ubuntu 24.04, parity_llama failing on empty goldens) and the library grown to twenty-six families with Ollaya's first-party lines joining (coba on Ettin encoders and the sura:0.8b/2b Qwen3.5 decoders, both distilled from pplx-decider:flash); pushed date refreshed to 2026-10-24.
- 2026-10-26 - Volatile re-verification after the 2026-10-25 push and v0.18.0: recorded the d1-omni, gliclass-v4, and d3 families joining (the site's count to twenty-nine), jeeves:9b moved to Jeeves v2 and the decider tags to Mapika's 2026-10-20 update, the MLX phases putting DeBERTa, Qwen3, Decision 1.0, and kev on the Apple GPU, parity smoke tiers K1 through K3, the redesigned site with a desktop-app release build, and the coba technical report's first arXiv draft; pushed date refreshed to 2026-10-25.
- 2026-10-30 - Volatile re-verification after the 2026-10-26 merges: a community jev-style family (Jev-Style-2B-Decision-v3, non-causal block attention plus a verdict readout) and the vLLM Semantic Router's Decision 2.0 (decision2) joined the repository without yet reaching the site, whose count re-read twenty-nine on the 2026-10-30 fetch, and the README took a new tagline and ring logo; pushed date moved to 2026-10-30.
- 2026-11-05 - Rotation re-verification, every cited URL re-fetched: decision2 reached the site, moving the count from twenty-nine to thirty (jev-style still unserved), the 2026-11-02 commits are site polish (a quieter home page, looping product demos, two Safari toolbar fixes) with no new release and the train still topping out at v0.18.0 (2026-10-25), and the pushed date moved to 2026-11-02; the HTML releases page returned 504 on the re-fetch while the releases API held.
- 2026-11-07 - Volatile re-verification after the 2026-11-06 pushes: three unreleased default-branch commits (startup model preloading behind `OLLAYA_PRELOAD`, timing headers on `/v1` responses, the weekly-stats page update), no new release past v0.18.0, the site's count re-read at thirty families with decision2 served and jev-style still unserved; pushed date moved to 2026-11-06.
- 2026-11-08 - Corrected the definition sentence, which still read twenty-nine families against the thirty the Status has recorded since decision2 reached the site on 2026-11-05; no other claim changed.
- 2026-11-11 - Volatile re-verification after the pushed_at move to 2026-11-10: branch activity, the default branch's newest commits still the three unreleased serving and site features, no new release past v0.18.0, and the site's family count re-read at thirty; forks refreshed to 91.
- 2026-11-15 - Rotation re-verification, all eleven cited URLs re-fetched: the superseded ollaya.dev/results page was rebuilt since the 2026-10-12 read, its 0.8.0-era counters gone and replaced by aggregates (75 model tags measured, 419,040 benchmark answers scored, 152,474 parity questions checked, 5,551 requests timed, newest measurement 2026-10-26) with the measurement software labeled Ollaya 0.19.0 past the v0.18.0 release train (no matching tag or release, so the no-new-release reading holds), a third disclosed desktop machine (RTX 4090, i9-13900K) and three contributor benches joining; the site's family count re-read at thirty with decision2 served and jev-style unserved, the releases HTML pages serving 200 again after the 2026-11-05 504s, and forks refreshed to 92.
- 2026-11-20 - Volatile re-verification after the 2026-11-19 pushes: three new default-branch commits (presets with state templates and requires and Decima's guard tags as decima:guard 1.2, Gemma 4 audio input on `/api/decide` with per-media calibration and an `ollaya calibrate` command, and queued work skipped past its client deadline), no new release past v0.18.0, and the site's family count re-read at thirty; forks refreshed to 93.
- 2026-11-22 - Volatile re-verification after the 2026-11-21 push: one new default-branch commit, an `OLLAYA_READ_ONLY` mode that refuses model-store changes over HTTP with 403 READ_ONLY (#178), no new release past v0.18.0; pushed date moved to 2026-11-21.
- 2026-11-29 - Volatile re-verification after the 2026-11-25 to 11-27 pushes (no release past v0.18.0): a daemon fix keeps request content out of the log (#180), and the 2026-11-27 site commits opened a hosted Ollaya Cloud (waitlist pages, sign-in, and `/try` on Ollaya Cloud starting on coba:68m-ternary, #182, #183, #185), the project's first hosted surface, recorded in Pricing as a waitlist with no published price or terms; pushed date moved to 2026-11-27.
- 2026-12-02 - Rotation re-verification, every cited URL re-fetched and live (v0.18.0 still the latest release): the 2026-12-01 default-branch batch added desktop sign-in to Ollaya Cloud with the Playground running on it (#184), the waitlist asking only for the email (#187), the Ollaya Cloud documentation page (#188), a Prometheus `/metrics` endpoint (#159), and a request's shared state run once in the kev and decider graphs (#169); the results page's counters re-read at 422,920 benchmark answers scored, 154,934 parity questions checked, and 5,590 requests timed (from 419,040, 152,474, and 5,551 on 2026-11-15), still on measurement software labeled 0.19.0; forks refreshed to 96 and the pushed date moved to 2026-12-01.
- 2026-12-04 - Rotation re-verification, every cited URL re-fetched and live (v0.18.0 still the latest release): no new commit past the 2026-12-01 default-branch batch, the results page's counters unchanged at 422,920 benchmark answers scored, 154,934 parity questions checked, and 5,590 requests timed (newest measurement 2026-11-10), the site's family count re-read at thirty, and the launch thread still at 618 points; nothing material moved.
- 2026-12-04 - Settled the coordinator's leader-figure flag at the handoff: bench.ollaya.dev still labels itself Edition 2026.10 but has grown to 67 models (from 36), and its RTX 5090 table now puts pplx-decider:flash first at 73.7 (127 ms, 10.4 GB) with jeb:27b second at 69.1 (264 ms, 16.2 GB) against the 67.8 (253 ms) leader figure of the 2026-10-17 first read, which is kept beside it; the 67.8 the flag cited is d3:flash's score, not jeb:27b's; fetched and re-cited.
- 2026-12-05 - Rotation re-verification, every cited URL re-fetched and live: the repository still pushed 2026-12-01 on the 2026-12-01 Ollaya Cloud batch with v0.18.0 (2026-10-25) still the latest release, the home page still listing 30 families beside the Ollama 0.40.6 comparison table and Apache-2.0, the results page counters unchanged at 75 model tags, 422,920 benchmark answers, and 5,590 timed requests, bench.ollaya.dev unchanged (Edition 2026.10, 67 models, pplx-decider:flash the leader), the TypeSafe compatibility page still naming typesafe-sdk 0.7.1, the launch thread at 618 points, Ollaya Cloud still a waitlist with no published price, and the Hub mirror count re-read at 29 repositories (15 on 2026-10-06).
- 2026-12-07 - Rotation re-verification, every cited URL re-fetched and live: the repository moved to pushed 2026-12-05 on three maintenance merges past the 2026-12-01 Ollaya Cloud batch (the MLX CI job pinned to macos-15, #189, the unused bytes, tokio-util, and chrono dependencies removed, #190, and the kev and decider export checks made to raise with the kev fork-graph gap bounded two ways, #191) with v0.18.0 (2026-10-25) still the latest release, the home page listing 30 open decision models (the count the 2026-12-05 read called 30 families) beside the Ollama 0.40.6 comparison table, the results page counters unchanged at 75 model tags, 422,920 benchmark answers, 154,934 parity questions, and 5,590 timed requests, bench.ollaya.dev unchanged (Edition 2026.10, 67 models, pplx-decider:flash the leader at 73.7 and 127 ms), the TypeSafe compatibility page still naming typesafe-sdk 0.7.1, and the launch thread at 618 points and 145 comments.
- 2026-12-13 - Rotation re-verification, every cited URL re-fetched and live: the repository still pushed 2026-12-05 with v0.18.0 (2026-10-25) still the latest release, the home page still listing 30 open decision models beside the Ollama 0.40.6 comparison table, the results page counters unchanged at 75 model tags, 422,920 benchmark answers, 154,934 parity questions, and 5,590 timed requests on software still labeled 0.19.0, bench.ollaya.dev unchanged (Edition 2026.10, 67 models, pplx-decider:flash the leader), the TypeSafe compatibility page still naming typesafe-sdk 0.7.1, the launch thread still at 618 points, Ollaya Cloud still a waitlist with no published price, and the Hub mirror count re-read at 29 repositories; nothing material moved.
- 2026-12-19 - Volatile re-verification after the pushed-date move to 2026-12-18 (no release past v0.18.0): one default-branch commit past the 2026-12-05 maintenance merges, the "Adapters as a model kind: encoder slice" merge (#179), and the home page re-read redesigned since the 2026-12-13 rotation (a browser-demo hero with sign-in leading the navigation; the thirty-model listing and the Ollama 0.40.6 comparison table no longer on the home page, the count still reading thirty on the /search enumeration, and the Ollaya Cloud waitlist entry giving way to sign-in with still no published price), the results page counters unchanged at 75 model tags, 422,920 benchmark answers, 154,934 parity questions, and 5,590 timed requests on software still labeled 0.19.0, bench.ollaya.dev unchanged (Edition 2026.10, 67 models, pplx-decider:flash the leader), and the Hub mirror count re-read at 29 repositories.
- 2026-12-27 - Rotation re-verification, every cited URL re-fetched and live: the repository still pushed 2026-12-18 on the adapters-as-a-model-kind merge (#179) with v0.18.0 (2026-10-25) still the latest release, the home page still in its redesigned form with sign-in leading the navigation and the /search enumeration still reading thirty open decision models, the results page counters unchanged at 75 model tags, 422,920 benchmark answers, 154,934 parity questions, and 5,590 timed requests on software still labeled 0.19.0, bench.ollaya.dev unchanged (Edition 2026.10, 67 models, pplx-decider:flash the leader), the TypeSafe compatibility page still naming SDK 0.7.1, the launch thread still at 618 points, and the Hub mirror count re-read at 29 repositories; nothing material moved.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Jev](../jev/index.md) - the closed model whose API Ollaya replicates wire for wire
- [Kev](../kev/index.md) - the single-family server whose checkpoints Ollaya also packages
- [Laya](../laya/index.md) - the encoder family that gives Ollaya its CPU-speed slice
- [Nimble](../nimble/index.md) - whose public human-labeled benchmark is the yardstick in Ollaya's Ollama comparison
- [Hybrid Execution Feature Matrix](../hybrid-execution-feature-matrix/index.md) - the category comparison this note joins

## References

- https://ollaya.dev/ - product surface: endpoints, 30 model families, platforms, Apache-2.0 licensing (re-fetched 2026-12-19, the home page redesigned with sign-in leading the navigation)
- https://ollaya.dev/search - the library enumeration: 30 families with per-model accuracy, latency, and sizes, including the first-party coba and sura lines and the d1-omni, gliclass-v4, and d3 families (re-fetched 2026-12-04, decision2 served and jev-style still unserved at the same thirty)
- https://github.com/ollaya-dev/ollaya - repository: Apache-2.0, created 2026-09-23, pushed 2026-12-18 on the adapters-as-a-model-kind merge (#179), releases v0.9.0 through v0.18.0 (GitHub API, as of 2026-12-27)
- https://github.com/ollaya-dev/ollaya/releases/tag/v0.18.0 - the v0.18.0 release notes: the d1-omni, gliclass-v4, and d3 families, jeeves:9b on Jeeves v2, the decider tags on Mapika's 2026-10-20 update, the MLX phases (DeBERTa, Qwen3, Decision 1.0, kev), parity smoke tiers K1-K3, the desktop app and site redesign, and the coba report draft (fetched 2026-10-26); re-fetched 2026-12-05
- https://ollaya.dev/results - the measurement page grounding the self-run comparison caution: 75 model tags measured with parity and latency records, on software labeled Ollaya 0.19.0 (re-fetched 2026-12-19)
- https://bench.ollaya.dev/ - Ollaya Bench, Edition 2026.10: model-level accuracy, latency, and VRAM tables on disclosed devices, pplx-decider:flash the current leader (re-read 2026-12-19)
- https://ollaya.dev/docs/typesafe-compatibility - the wire-identical TypeSafe API documentation, including SDK 0.7.1 compatibility; re-fetched 2026-12-05, the typesafe-sdk 0.7.1 wire-schema statement unchanged
- https://huggingface.co/ollaya-dev - the pinned model mirrors backing the pull-from-source pulls (Hugging Face API, as of 2026-12-05)
