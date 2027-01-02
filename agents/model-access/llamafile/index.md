---
title: llamafile
created: 2026-10-07
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, model-access, local-inference, single-file, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers distributing or running open-weight models locally, and anyone comparing the local-serving family in this category.
  Assumes you know what a GGUF weights file is.
---

llamafile is Mozilla's single-file LLM distribution format: it folds llama.cpp and Cosmopolitan Libc into one executable so a weights file and its runtime become a single binary that runs on six operating systems with no installation.

**llamafile attacks distribution rather than serving: where Ollama, the family's incumbent, gives your machine a model registry and a daemon, llamafile gives one person a file they can hand to another person, which is why it remains the only member here whose unit of delivery is an email attachment.**

## What it is

A Mozilla Builders project launched November 2023, built by Justine Tunney (the Cosmopolitan Libc author) and now revamped by Mozilla.ai, licensed Apache-2.0 with its llama.cpp changes MIT so they can move upstream (26,232 stars, pushed 2026-10-12, as of 2026-10-14).
You point it at a GGUF weights file and get one cross-platform binary containing the weights, the inference engine, and a web UI, runnable on macOS, Linux, Windows, and the BSDs across six OS targets, on CPU or GPU, with no install step.
The same packaging ships whisperfile, a single-file speech-to-text and translation tool on whisper.cpp.
Release 0.10.6 (September 2026) moved to a new build system on the 0.10 line, and the project publishes pre-built llamafiles for popular models through Mozilla's docs.

## Status

**Active.**
Pushed 2026-12-31, with PRs still landing, the latest #1115 (2026-12-30).
Latest release 0.10.7, published 2026-12-04.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=mozilla-ai/llamafile&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=mozilla-ai/llamafile&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=mozilla-ai/llamafile&type=date&legend=top-left" />
</picture>

## Strengths

- The lowest-friction distribution story in local inference: one file, no installer, no runtime setup, six OSes.
- Cosmopolitan's reproduction promise, a given llamafile running the same weights the same way indefinitely, is unique in a category where toolchains churn monthly.
- GPU and dlopen support inside a single binary, so it is not a toy CPU-only path.
- Mozilla stewardship and Apache-2.0 licensing make it the least commercially exposed member of the family.

## Cautions

- Massive single binaries (weights plus engine) are clumsy to update: a new model version means a new multi-gigabyte file, where Ollama pulls a manifest.
- No model registry or discovery layer; you bring your own GGUF or use Mozilla's pre-built set.
- Slower release cadence than llama.cpp itself, so fresh architecture support lags the upstream engine.
- Windows cannot run a single-file llamafile over 4GB at all, the limit the README now leads with (the workaround is the plain binary plus external weights), and the x64 build requires AVX (Intel Core 2006+ or AMD K8 2003+), with AVX2 and AVX512 used only when present.

## Pricing

Free and open source (Apache-2.0, with llama.cpp changes MIT); there is no paid tier, so pricing does not apply.
Costs are your own hardware and the weights you bundle.

## Compared to

- [Ollama](../ollama/index.md): the registry-and-daemon incumbent; choose llamafile when the artifact must travel as one file, Ollama when a managed local model store matters more.
- [Magnitude](../magnitude/index.md): the self-optimizing inference engine; llamafile optimizes for distribution, Magnitude for kernel performance on your device.
- [LiteLLM](../litellm/index.md): the self-hosted gateway over cloud APIs; llamafile removes the cloud from the picture entirely.

## Bottom line

**Recommended for distributing a fixed model to non-technical recipients, offline environments, and archival use where the weights must stay runnable, and for the six-OS no-install demo.**
Not as a daily driver for people who churn models weekly, and not for serving agents that want a registry, quotas, or a daemon.

## Changes

- 2026-10-07 - Created.
- 2026-10-21 - Full re-verification correction: the x64 requirement is AVX (Intel Core 2006+ or AMD K8 2003+), not the AVX2 requirement this note claimed, and the README's compatibility note is now the 4GB Windows single-file limit; the caution moved to the corrected claim grounded in the supported-systems docs, which joined the references.
- 2026-11-03 - Rotation re-verification: every cited URL re-fetched live (repository, API, releases, README, launch post, docs hub, and the supported-systems page) with every claim held, 0.10.6 still the latest release and the repo pushed 2026-10-12 unchanged; nothing moved.
- 2026-11-07 - Push refresh: the default branch moved 2026-11-04 to 11-05 with a llama.cpp v0.8.0 sync, a transcribefile sync to transcribe.cpp v0.4.1 that re-enabled Metal, an ARM legacy-quant fix, and decision-model support on a /v1/systemone endpoint in CLI and chat modes (#1082), making llamafile the third local-serving member here to read decision models after LocalAI and Ollama; 0.10.6 is still the latest release and no cited claim otherwise moved.
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched live (repository page, API, commits, releases, README, launch post, docs hub, and the supported-systems page) with every claim held; pushed_at still 2026-11-09 on the side-branch push with the default branch ending at the 2026-11-05 decision-models commit, 0.10.6 still the latest release, and nothing moved.
- 2026-12-02 - Push refresh: the default branch took one fix on 2026-12-01 (a heap buffer overflow in print_image() when llamafile chat uploads a tall, narrow image, #1093), with 0.10.6 still the latest release; the repo pushed 2026-12-01; stars stand at their 2026-10-14 verification.
- 2026-12-05 - Release refresh: 0.10.7 released 2026-12-04, the first release since 0.10.6 of 2026-09-15 (documentation for the API server and built-in tools, a unified /stats across both chat backends, an Agentfile at version 0.0000001, and a draft llama.cpp update), so 0.10.6 is no longer the latest release; the repo pushed 2026-12-04.
- 2026-12-08 - Push refresh and rotation re-verification: every cited URL re-fetched live (the repository page, the API, the commits, the releases, the README, the LICENSE, the launch post, the docs hub, and the supported-systems page, the three API URLs through the authenticated API) with every claim held, the 2026 release count corrected from four to seven (0.10.1 through 0.10.7), and the default branch's 2026-12-06 version bump to 0.10.8 and 2026-12-07 Windows exit-code fix (#1098) recorded, with 0.10.7 still the latest release; the repo pushed 2026-12-07.
- 2026-12-11 - Push refresh: the 12-08 evening through 12-10 default-branch commits updated llama.cpp to v1.1.1 (#1097), ended a tool command's whole process tree on timeout or stop in Windows (#1099), ran the integration tests on Windows from a clean checkout (#1101), built backend_ops_test with the project's compile flags (#1100), stopped repacking Q4_0/Q8_0 weights on ARM CPU (#1102), registered GPU modules ahead of the CPU backend so --fit counts the mmproj (#1103), fixed chatbot /upload and /dump paths with spaces (#1104), and documented GGML_VK_DISABLE_FA_FLIP for degraded long prompts with Vulkan on NVIDIA (#1105), with 0.10.7 still the latest release; the repo pushed 2026-12-10; stars stand at their 2026-10-07 verification.
- 2026-12-15 - Push refresh: the default branch took one commit (transcribefile synced to transcribe.cpp v0.6.0 with Metal re-enabled, #1109, 2026-12-14), with 0.10.7 still the latest release and the repo pushed 2026-12-15 per the API; stars stand at their 2026-10-07 verification.
- 2026-12-16 - Push refresh: the default branch took one commit moving the build to cosmocc 5.1.0 (#1111, 2026-12-15), with 0.10.7 still the latest release and the repo pushed 2026-12-16 per the API; stars stand at their 2026-10-07 verification.
- 2026-12-17 - Push refresh: the default branch added ARM SME BF16 support (#1106, 2026-12-16), with 0.10.7 still the latest release and the repo pushed 2026-12-16 per the API; stars stand at their 2026-10-07 verification.
- 2026-12-22 - Push refresh: the default branch took two commits 2026-12-21 (agentfile's agent.cpp moved to upstream main with its patches trimmed, #1114, and concurrent image request tests on the server, #1113), with 0.10.7 still the latest release and the repo pushed 2026-12-21 per the API; stars stand at their 2026-10-07 verification.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched live (the repository page, the API, the commits, the releases, the README, the LICENSE, the launch post, the docs hub, and the supported-systems page) with every claim held, 0.10.7 still the latest release and the repo pushed 2026-12-21 unchanged; the recorded 12-17 read missed the agentfile -hf model download (#1112), now listed beside the 12-14 through 12-21 train; stars stand at their 2026-10-07 verification.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Ollama](../ollama/index.md) - the registry-and-daemon counterpart in the local-serving family
- [Magnitude](../magnitude/index.md) - the performance-focused local inference engine
- [LiteLLM](../litellm/index.md) - the gateway alternative for teams routing cloud providers instead
- [Model Access Feature Matrix](../model-access-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/mozilla-ai/llamafile - the repository, README, licensing badge, whisperfile, and the 0.10 build-system note.
- https://api.github.com/repos/mozilla-ai/llamafile - the repository API: created 2023-09-10, pushed 2026-12-31, and the NOASSERTION license field behind the short LICENSE file.
- https://api.github.com/repos/mozilla-ai/llamafile/commits?since=2026-11-04T00:00:00Z - the default-branch commit feed behind the pushed date and the PR numbering (latest #1115, 2026-12-30).
- https://hacks.mozilla.org/2023/11/introducing-llamafile/ - the launch announcement: the six-OS goal, Justine Tunney's authorship, and the Apache-2.0 plus MIT split.
- https://docs.mozilla.ai/llamafile - the Mozilla.ai docs hub, the pre-built llamafiles, and the whisperfile surface.
- https://docs.mozilla.ai/llamafile/reference/support - the supported-systems page grounding the CPU claim: AMD64 requires AVX (Intel Core 2006+ or AMD K8 2003+), with AVX2, AVX512, FMA, F16C, and VNNI conditionally enabled at runtime.
- https://api.github.com/repos/mozilla-ai/llamafile/releases - the releases feed: 0.10.7 published 2026-12-04, the latest release.
- https://raw.githubusercontent.com/mozilla-ai/llamafile/HEAD/README.md - the llama.cpp plus Cosmopolitan architecture and the 4GB Windows single-file limit the Cautions carry.
- https://raw.githubusercontent.com/mozilla-ai/llamafile/HEAD/LICENSE - the LICENSE file: the Apache 2.0 notice with the Mozilla Foundation copyright, the short form behind GitHub's NOASSERTION field. <!-- preflight-license: unknown -->
