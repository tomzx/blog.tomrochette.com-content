---
title: PicoClaw
created: 2026-08-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, assistant-runtimes, personal-assistants, golang, edge, risc-v, open-source, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers who want an assistant that runs on tiny or old hardware, or anyone watching the RISC-V edge story.
  Assumes you know what a cross-compiled binary is and accept pre-1.0 software.
---

PicoClaw is Sipeed's ultra-light personal assistant in Go (MIT): one binary that runs on $10 RISC-V boards in 10-20MB of RAM, an independent implementation inspired by NanoBot rather than a fork of OpenClaw.

**PicoClaw proves the assistant runtime has become a compile target: when an assistant fits in 10MB, the category stops being software you run and becomes hardware you buy, and Sipeed sells the board, which is a business model nobody else in the family has.**

## What it is

Written in Go from scratch through what the README calls a self-bootstrapping process (the agent itself drove the architecture migration), cross-compiled for x86_64, ARM64, MIPS, RISC-V, and LoongArch.
The company behind it, [Sipeed](https://sipeed.com), sells the LicheeRV-Claw board on AliExpress to run it, an Android APK exists at picoclaw.io, and the feature set is full-family: MCP server management, a Web UI, channels including Matrix, IRC, WeCom, WeChat, and Discord, providers including Kimi, MiniMax, Xiaomi MiMo, AWS Bedrock, and Azure.
It reached 20k stars in 17 days from a February 2026 start.

## Status

Active on side branches, pre-1.0, and explicit about both.
30,020 stars and 4,449 forks as of 2026-10-14 since creation on 2026-02-04, 31 open issues and pull requests (21 of them issues) as of 2027-01-01, v0.3.1 still the latest release (2026-07-03) after the v0.2.x line through May, with main's last commit on 2026-08-19 while the repo-level pushed-at carries side-branch pushes through 2026-12-31.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=sipeed/picoclaw&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=sipeed/picoclaw&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=sipeed/picoclaw&type=date&legend=top-left" />
</picture>

**The README carries two unusual banners: a do-not-deploy-to-production-before-v1.0 warning, and a scam notice that no official PicoClaw cryptocurrency exists and picoclaw.io is the only official domain, both signs of attention arriving faster than governance.**
The official domain's TLS certificate, expired on 2026-09-10 and still broken as of 2026-09-27, was renewed by 2026-09-29 (valid through 2027-04-14), so picoclaw.io serves normally again and docs.picoclaw.io is no longer the only working entry point.
The naming ladder extended below it in earlier reads (SmolClaw microvm, FemtoClaw for ESP32 and Raspberry Pi Pico), which told you the size race had become a meme; neither name is on the README, the site, or the docs as of 2026-12-13.
**The liveness signal has moved off main: the default branch has not committed since 2026-08-19, the release line has been quiet since v0.3.1 in July, and side-branch pushes carry what activity remains, so treat the repo-level pushed date as a weak signal here.**

## Strengths

- The footprint claim is real enough to change deployment thinking: 10-20MB RAM puts an assistant on hardware nothing else in the family can touch.
- Hardware vendor stewardship means the software and the board ship as one story, including Android.
- MCP support and a Web UI at this size is more surface than the memory number suggests.
- 36 open issues and pull requests at 30k stars keeps the tracker among the category's tidiest (only PrivateGPT's hand-curated tracker sits lower).

## Cautions

- Pre-1.0 by its own banner, with unresolved security issues expected; do not hand it production credentials yet.
- Scam tokens and lookalike domains are active; the README maintains the warning list.
- The China-centered provider defaults (Kimi, MiniMax, MiMo, Sogou search) may need replacing for Western stacks.
- Vendor benchmarks (the 99-percent-less-memory-than-OpenClaw comparison) come from the company selling the boards.

## Pricing

Free and open source under MIT.
The hardware costs money (LicheeRV-Claw on AliExpress), and model usage is BYOK.

## Compared to

- [ZeroClaw](../zeroclaw/index.md): also a single binary, Rust and Pi-scale; PicoClaw goes further down to microcontrollers and ships with its own hardware.
- [NanoClaw](../nanoclaw/index.md): isolation-first at normal machine scale; PicoClaw is footprint-first everywhere.
- [OpenClaw](../openclaw/index.md): the root ecosystem; none of its channel depth survives at 10MB.

## Bottom line

**Recommended for edge, salvage-hardware, and embedded projects where an assistant was previously unthinkable.**
Not for your primary assistant on a real machine, pre-1.0 is pre-1.0.
My disagreeable claim: the size race is now the category's main axis of progress, and PicoClaw's board-plus-binary bundle is the first assistant business model that does not depend on anyone's API margins staying friendly.

## Changes

- 2026-08-27 - Created in the Assistant runtimes category seed covering the OpenClaw variants, recording Sipeed's Go-from-scratch implementation.
- 2026-08-30 - Corrected the release line to v0.3.1 of 2026-07-03.
- 2026-09-20 - Recorded that picoclaw.io's TLS certificate expired on 2026-09-10 and remains expired, leaving docs.picoclaw.io as the working official entry point.
- 2026-09-29 - Recorded that the picoclaw.io TLS certificate was renewed (valid through 2027-04-14), ending the expired-cert break recorded on 2026-09-20.
- 2026-10-07 - Added the sipeed/picoclaw star history chart to the Status section.
- 2026-10-18 - Rotation re-verification: every cited URL re-fetched live, v0.3.1 (2026-07-03) confirmed still the latest release and both README banners (the production warning and the scam notice) intact, and the surface growth recorded (the README now documents 19-plus channel platforms, 30-plus model providers, and skills installable from the ClawHub registry), with refreshed adoption numbers.
- 2026-10-25 - Rotation re-verification: every cited URL re-fetched live (repo and README, the releases API, picoclaw.io, docs.picoclaw.io, the Show HN thread via Algolia), v0.3.1 (2026-07-03) confirmed still the latest release, both README banners intact, the official site and docs serving normally, and the site's marketing figures (<10MB RAM, under-1-second boot, 16-plus channels) confirmed live, with refreshed adoption numbers.
- 2026-10-30 - Rotation re-verification: every cited URL re-fetched live (repo and README, the releases API, picoclaw.io and docs.picoclaw.io with valid TLS, the Show HN thread via Algolia, the NanoBot inspiration repo), v0.3.1 (2026-07-03) confirmed still the latest release, both README banners (the production warning and the scam notice) and the site's <10MB RAM and 1-second-boot figures intact, with refreshed adoption numbers.
- 2026-11-04 - Out-of-rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, picoclaw.io, docs.picoclaw.io, the Show HN thread via Algolia, the NanoBot inspiration repo), v0.3.1 (2026-07-03) confirmed still the latest release and both README banners (the production warning and the scam notice) intact, and the default branch recorded quiet since 2026-08-19 with pushes moving on side branches through 2026-10-30 and the release line stalled since July, with refreshed adoption numbers.
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, picoclaw.io and docs.picoclaw.io both serving normally with the marketing figures intact, the Show HN thread, the NanoBot inspiration repo), v0.3.1 (2026-07-03) confirmed still the latest release, both README banners (the production warning and the scam notice) intact, and the default branch confirmed still quiet since 2026-08-19 with side-branch pushes through 2026-11-05, with refreshed adoption numbers.
- 2026-11-20 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, picoclaw.io and docs.picoclaw.io serving normally with the marketing figures intact, the Show HN thread, the NanoBot inspiration repo), v0.3.1 (2026-07-03) confirmed still the latest release, both README banners (the production warning and the scam notice) intact, and the default branch confirmed still quiet since 2026-08-19 with side-branch pushes through 2026-11-05.
- 2026-12-01 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, picoclaw.io with its certificate valid through 2027-04-14, docs.picoclaw.io, the Show HN thread via Algolia, the NanoBot inspiration repo), v0.3.1 (2026-07-03) confirmed still the latest release, both README banners (the production warning and the scam notice) and the 10 to 20 MB RAM note intact, the default branch still quiet since 2026-08-19 with the repo-level pushed-at unchanged at 2026-11-26, with refreshed issue counts.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, picoclaw.io with its certificate valid through 2027-04-14, docs.picoclaw.io, the Show HN thread via Algolia at 11 points, the NanoBot inspiration repo), v0.3.1 (2026-07-03) confirmed still the latest release, both README banners (the production warning and the no-crypto scam notice with picoclaw.io the only official domain) and the 10MB RAM and sub-1-second boot marketing figures intact, the default branch still quiet since 2026-08-19 with the repo-level pushed-at unchanged at 2026-11-26, with refreshed issue counts.

- 2026-12-11 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, picoclaw.io with its certificate valid through 2027-04-14, docs.picoclaw.io, the Show HN thread via Algolia at 11 points, the NanoBot inspiration repo), v0.3.1 (2026-07-03) confirmed still the latest release, both README banners (the production warning and the no-crypto scam notice with picoclaw.io the only official domain) and the 10MB RAM and sub-1-second boot marketing figures intact, the default branch still quiet since 2026-08-19 with the repo-level pushed-at unchanged at 2026-11-26, with refreshed issue counts.
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, picoclaw.io with its certificate validity through 2027-04-14 re-read off the live TLS handshake, docs.picoclaw.io, the Show HN thread via Algolia at 11 points, the NanoBot inspiration repo), v0.3.1 (2026-07-03) confirmed still the latest release, both README banners (the production warning and the no-crypto scam notice with picoclaw.io the only official domain), the 10MB RAM and sub-1-second boot figures, the 16-plus-channels count, and the Kimi, MiniMax, Xiaomi MiMo, AWS Bedrock, and Azure provider table intact, the default branch still quiet since 2026-08-19 with the repo-level pushed-at unchanged at 2026-11-26, and the naming-ladder sentence corrected (SmolClaw and FemtoClaw have left the README, the site, and the docs), with refreshed issue counts.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, picoclaw.io with its certificate validity through 2027-04-14 re-read off the live handshake, docs.picoclaw.io, the Show HN thread via Algolia at 11 points, the NanoBot inspiration repo), v0.3.1 (2026-07-03) confirmed still the latest release, both README banners (the production warning and the no-crypto scam notice with picoclaw.io the only official domain) and the 10MB RAM and sub-1-second boot figures intact, the default branch still quiet since 2026-08-19 with the repo-level pushed-at unchanged at 2026-11-26, the naming ladder still absent, with the issue count refreshed (36 open issues and pull requests, 26 of them issues).
- 2026-12-22 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, picoclaw.io, docs.picoclaw.io, the Show HN thread via Algolia at 11 points, the NanoBot inspiration repo), v0.3.1 (2026-07-03) confirmed still the latest release, both README banners (the production warning and the no-crypto scam notice with picoclaw.io the only official domain) intact, the default branch still quiet since 2026-08-19 with the repo-level pushed-at unchanged at 2026-11-26, and the naming ladder still absent, with the issue count refreshed (37 open issues and pull requests, 25 of them issues).
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, picoclaw.io with its certificate validity through 2027-04-14 re-read off the live handshake, docs.picoclaw.io, the Show HN thread via Algolia at 11 points, the NanoBot inspiration repo), v0.3.1 (2026-07-03) confirmed still the latest release, both README banners (the production warning and the no-crypto scam notice with picoclaw.io the only official domain) intact, the default branch still quiet since 2026-08-19 with the repo-level pushed-at unchanged at 2026-11-26, and the naming ladder still absent, with the issue count refreshed (36 open issues and pull requests, 25 of them issues).
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched live (repo, picoclaw.io, docs.picoclaw.io, the Show HN thread via Algolia, the NanoBot inspiration repo) with the releases/latest endpoint and the raw README re-read off the API, v0.3.1 (2026-07-03) confirmed still the latest release, both README banners (the production warning and the no-crypto scam notice with picoclaw.io the only official domain) intact, the default branch still quiet since 2026-08-19 with the repo-level pushed-at unchanged at 2026-11-26, and the naming ladder still absent, with the issue count refreshed (37 open issues and pull requests, 25 of them issues).

- 2027-01-01 - Rotation re-verification: every cited URL re-fetched live (repo and releases/latest APIs, the raw README, picoclaw.io with its certificate valid through 2027-04-14 re-read off the live handshake, docs.picoclaw.io, the Show HN thread, the NanoBot inspiration repo), v0.3.1 (2026-07-03) confirmed still the latest release, both README banners (the production warning and the no-crypto scam notice with picoclaw.io the only official domain) intact, the naming ladder still absent, the default branch still quiet since 2026-08-19, and the repo-level pushed-at moved to 2026-12-31 with the side-branch pushes resuming, with the issue count refreshed (31 open issues and pull requests, 21 of them issues).

## See also

- [ZeroClaw](../zeroclaw/index.md) - the Pi-scale Rust sibling
- [Assistant Runtimes Feature Matrix](../assistant-runtimes-feature-matrix/index.md) - the family compared
- [OpenClaw](../openclaw/index.md) - the root it refuses to need
- [NanoClaw](../nanoclaw/index.md) - the isolation-first sibling

## References

- https://github.com/sipeed/picoclaw - README: footprint, architectures, security banners, release news
- https://api.github.com/repos/sipeed/picoclaw - stars, forks, issues as of 2026-12-26
- https://picoclaw.io - official site (the only official domain per the scam notice); its TLS certificate expired 2026-09-10, was renewed by 2026-09-29 with validity through 2027-04-14, and the site serves normally
- https://docs.picoclaw.io/ - official documentation
- https://news.ycombinator.com/item?id=46955793 - the launch-era Show HN (11 points)
- https://github.com/HKUDS/nanobot - the stated inspiration (48,437 stars)
