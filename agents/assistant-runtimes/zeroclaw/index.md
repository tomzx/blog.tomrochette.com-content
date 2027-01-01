---
title: ZeroClaw
created: 2026-08-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, assistant-runtimes, personal-assistants, rust, open-source]
readability: 3
audience_notes: >
  Engineers who want a personal agent runtime as a single static binary they can drop on any machine, including a Raspberry Pi.
  Assumes you know why a compiled binary changes the trust conversation and what BYOK means.
---

ZeroClaw is zeroclaw-labs' personal agent runtime: a single Rust binary (dual MIT/Apache-2.0) that talks to about 20 model providers, reaches the world through 30+ channels, and acts through tools including hardware, all on your own machine.

**ZeroClaw bets the frontier is compile-time: one Rust binary with no runtime sprawl is the ownership answer for people who do not trust a Node process with their messages, and its motto (you own the agent, the data, and the machine) is a requirements list the others treat as marketing.**

## What it is

Install with a curl script (or a Rust-free PowerShell path on Windows), run `zeroclaw quickstart`, and one binary becomes the assistant: providers span Anthropic, OpenAI, Ollama, and roughly twenty others, channels span Discord, Telegram, Matrix, email, voice, webhooks, and your own CLI, and tools cover shell, browser, HTTP, hardware, and custom MCP servers.
Everything runs locally with your keys in your workspace, and the docs ship as a translated book with the architecture and a stated four-opinion philosophy.
An Android port ([ZeroClaw-Android](https://github.com/Natfii/ZeroClaw-Android), 308 stars) ran agents 24/7 on your phone with a native Rust core and 25+ providers, but its owner archived the repository read-only in March 2026, judging the near-fully AI-generated codebase too unsafe to keep driving, and community threads still run ZeroClaw itself on a Raspberry Pi.

## Status

Active and large, but quietly so.
32,977 stars and 4,976 forks as of 2026-10-14 since creation on 2026-02-13, last committed on 2027-01-01 with 1,063 open issues and pull requests (677 of them issues) as of 2027-01-01, Apache-2.0/MIT dual licensed.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=zeroclaw-labs/zeroclaw&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=zeroclaw-labs/zeroclaw&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=zeroclaw-labs/zeroclaw&type=date&legend=top-left" />
</picture>

v0.8.6 (2026-10-18) ended the v0.8.5 hold from 2026-09-05: 573 commits whose headline is a WebAssembly plugin host (the 64-bit binaries grow about 24 percent) alongside a batch of fail-closed security defaults, longer admin-gated pairing codes, authenticated remote connections, browser automation becoming a separate opt-in, and filesystem and Git tools confined to allowed roots.
v0.8.7 followed on 2026-10-27 (81 commits, 19 contributors), a security and maintenance follow-up: the plugin host moves to patched Wasmtime 48.0.7 against published RustSEC advisories, TLS certificate verification moves to maintained rustls-webpki roots, the container images rebuild with CA bundles that no longer trust the distrusted emSign chains, and five of v0.8.6's plugin known issues get fixed, with precompiled plugins required to rebuild for the new Wasmtime.
v0.9.0 landed 2026-11-12 (117 commits, 22 contributors), the first release where people other than the operator can sign in: dashboard sign-in through your own OpenID Connect provider, non-administrator accounts getting their own scoped chat bounded by permission profiles, the dashboard servable through a ZeroRelay, a CLI-only server build that installs without the dashboard, and the configuration moving to schema version 4 with breaking changes flagged in the release notes.
v0.9.1 landed 2026-12-13 (533 commits, 77 contributors): turn steering in ZeroCode, Telegram group trust, and eight new model and web search providers, alongside a shell path-check security fix (GHSA-c465-588p-7gpc) with tightened checks for tools, webhooks, and unattended runs, and three breaking changes: the Gemini CLI provider and tool removed, IRC and Twitch moved to plugins, and the certificate ledger upgraded from version 2 to 4.
**Its HN footprint is nearly empty (threads at 2 to 8 points), so the star growth ran through Discord and word of mouth, a missing community discussion record that is itself the signal to verify before relying on it.**

## Strengths

- Single-binary deployment kills the dependency conversation: copy, run, done, on a Pi if you like.
- 30+ channels including voice and webhook paths, the widest surface in the lightweight family.
- Dual licensing and edition-2024 Rust signal engineering seriousness.
- The hardware tool path makes it the variant for physical projects, though the community Android port was archived in March 2026.

## Cautions

- Thin independent coverage: almost no third-party writing or discussion to check claims against.
- Hardware tools are a foot-gun by design; the trust question moves from the codebase to the tool grant.
- 1,336 open issues and pull requests as of 2026-12-18 against a labs team you cannot size from outside.
- The security suite ecosystem (clawsec) names OpenClaw, PicoClaw, and NanoClaw but not ZeroClaw, so the audit tooling has not caught up.

## Pricing

Free and open source under MIT OR Apache-2.0.
No paid tier as of 2026-09-22.

## Compared to

- [NanoClaw](../nanoclaw/index.md): the other shrink-the-root bet, via containers and auditable code instead of compilation; choose NanoClaw to read the code, ZeroClaw to stop needing to.
- [OpenClaw](../openclaw/index.md): the ecosystem root; choose it for companion apps and channel depth.
- [PicoClaw](../picoclaw/index.md): also a single binary, but Go and hardware-first with a vendor behind it.

## Bottom line

**Recommended for Rust shops, Pi deployments, and anyone whose answer to "can I trust it" is "I can deploy it".**
Not for ecosystems (it has none yet) or for anyone who needs third-party verification before trusting a runtime.
The disagreeable claim I will defend: an assistant you cannot read is safer as a static binary than as a container you also cannot read, and ZeroClaw is the only family member candid about that trade.

## Changes

- 2026-08-27 - Created in the Assistant runtimes category seed, recording the compile-time ownership thesis and thin HN footprint.
- 2026-09-12 - Recorded that the Android port was archived read-only in March, so it is no longer an active strength.
- 2026-10-06 - Recorded the release line (v0.8.5, 2026-09-05, still latest) and refreshed adoption numbers.
- 2026-10-07 - Added the zeroclaw-labs/zeroclaw star history chart to the Status section.
- 2026-10-18 - Recorded v0.8.6 (2026-10-18), ending the v0.8.5 hold: a WebAssembly plugin host (binaries about 24 percent larger), fail-closed security defaults (admin-gated pairing codes, authenticated remote connections, opt-in browser automation, allowed-roots confinement for filesystem and Git tools), and refreshed adoption numbers.
- 2026-10-26 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, README, the docs book, the archived Android port, the HN thread), v0.8.6 (2026-10-18) confirmed still the latest release, the README's ownership motto and provider/channel/tool counts intact, and the Android port confirmed still archived, with refreshed adoption numbers.
- 2026-10-28 - Recorded v0.8.7 (2026-10-27, 81 commits from 19 contributors): patched Wasmtime 48.0.7 in the plugin host against published RustSEC advisories, rustls-webpki TLS verification, container images rebuilt without the distrusted emSign chains, five plugin known-issue fixes, and a required rebuild of precompiled plugins, with refreshed adoption numbers.
- 2026-11-03 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the docs book, the archived Android port, the HN thread), v0.8.7 (2026-10-27) confirmed still the latest release, the ownership motto, the provider, channel, and tool counts, and the four-opinion philosophy intact, and the Android port confirmed still archived, with refreshed adoption numbers.
- 2026-11-08 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the docs book, the archived Android port, the HN thread), v0.8.7 (2026-10-27) confirmed still the latest release, the ownership motto and the provider, channel, and tool counts intact, the Android port confirmed still archived at 307 stars, and the Cautions open-issue figure corrected from a stale 1,060 to the current count, with refreshed adoption numbers.
- 2026-11-13 - Recorded v0.9.0 (2026-11-12, 117 commits from 22 contributors, the first release with non-operator sign-in: OIDC dashboard accounts, permission-scoped non-admin chat, a ZeroRelay-served dashboard, a CLI-only server build, and config schema version 4 with breaking changes), with refreshed adoption numbers.
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the docs book, the archived Android port at 306 stars, the HN thread via Algolia), v0.9.0 (2026-11-12) confirmed still the latest release, the ownership motto and the provider, channel, and tool counts intact, the README's config schema still version 4, and the Android port confirmed still archived, with refreshed adoption numbers.
- 2026-12-03 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the docs book introduction, the archived Android port, the HN thread via Algolia, the v0.9.0 release notes), v0.9.0 (2026-11-12) confirmed still the latest release, the ownership motto and the provider, channel, and tool counts intact, the four-opinion philosophy still the docs book's framing, the Android port confirmed still archived, the Hacker News thread still at 6 points, the README's config section now labeling its example a V3 config while the v0.9.0 release notes still name schema version 4 (a README wording lag to re-check next rotation), with the push and open-issue figures refreshed.
- 2026-12-08 - Refreshed the open issue count and the last commit date (v0.9.0 still the latest release).
- 2026-12-09 - Refreshed the open issue count and the last commit date (v0.9.0 still the latest release).

- 2026-12-11 - Refreshed the open issue count and the last commit date (v0.9.0 still the latest release).
- 2026-12-12 - Refreshed the open issue count and the last commit date (v0.9.0 still the latest release).
- 2026-12-13 - Refreshed the open issue count and the last commit date (v0.9.0 still the latest release); the README's V3-config wording lag named on 2026-12-03 persists.
- 2026-12-14 - Recorded v0.9.1 (2026-12-13, 533 commits from 77 contributors: ZeroCode turn steering, Telegram group trust, eight new model and web search providers, the GHSA-c465-588p-7gpc shell path-check fix with tightened tool, webhook, and unattended-run checks, and the breaking changes: Gemini CLI provider and tool removed, IRC and Twitch moved to plugins, certificate ledger upgraded from version 2 to 4), with the open issue count refreshed; the README's V3-config wording lag persists through v0.9.1.
- 2026-12-17 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the docs book introduction, the archived Android port at 306 stars, the HN thread), v0.9.1 (2026-12-13) confirmed still the latest release, the ownership motto, the provider and channel counts, and the four-opinion philosophy intact, the Android port confirmed still archived, and the README's config example still labeled a V3 config while naming schema version 4 current (the wording lag persists), with the push and open-issue figures refreshed.

- 2026-12-18 - Refreshed the open issue count and the last push date (v0.9.1 still the latest release).
- 2026-12-20 - Refreshed the open issue count and the last push date (v0.9.1 still the latest release).
- 2026-12-23 - Refreshed the open issue count and the last push date (v0.9.1 still the latest release).
- 2026-12-28 - Refreshed the open issue count and the last push date (v0.9.1 still the latest release).
- 2026-12-29 - Refreshed the open issue count and the last push date (v0.9.1 still the latest release, the default branch's last commit moved to 2026-12-29).
- 2026-12-30 - Refreshed the open issue count and the last push date (the default branch's last commit moved to 2026-12-30, v0.9.1 still the latest release).

- 2027-01-01 - Refreshed the open issue count and the last-committed date (v0.9.1 still the latest release).

## See also

- [OpenClaw](../openclaw/index.md) - the root runtime
- [Assistant Runtimes Feature Matrix](../assistant-runtimes-feature-matrix/index.md) - the family compared
- [NanoClaw](../nanoclaw/index.md) - the read-the-code alternative
- [PicoClaw](../picoclaw/index.md) - the even smaller sibling

## References

- https://github.com/zeroclaw-labs/zeroclaw - README: runtime model, providers, channels, tools
- https://api.github.com/repos/zeroclaw-labs/zeroclaw - stars, forks, issues as of 2026-10-10
- https://api.github.com/repos/zeroclaw-labs/zeroclaw/releases - v0.9.0 (2026-11-12, the first non-operator sign-in release), v0.8.7 (2026-10-27, the security follow-up), v0.8.6 (2026-10-18), and v0.8.5 (2026-09-05, the 43-day hold v0.8.6 ended)
- https://api.github.com/repos/zeroclaw-labs/zeroclaw/releases/latest - v0.9.1 (2026-12-13: ZeroCode turn steering, Telegram group trust, eight new model and web search providers, the GHSA-c465-588p-7gpc shell path-check fix, and the breaking changes: Gemini CLI provider and tool removed, IRC and Twitch moved to plugins, certificate ledger upgraded from version 2 to 4)
- https://docs.zeroclaw.com/master/en/introduction.html - the documentation book
- https://github.com/Natfii/ZeroClaw-Android - the Android port, archived read-only in March 2026 (305 stars)
- https://news.ycombinator.com/item?id=47047192 - the launch-era thread (6 points, the thin-footprint evidence)
