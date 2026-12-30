---
title: nono
created: 2026-10-07
updated: 2026-12-30
readability: 3
audience_notes: >
  Engineers who want an agent fenced at the kernel level and care most about what happens when the agent calls git, gh, curl, or kubectl.
  Assumes you know what Landlock, seccomp, and an L7 proxy are.
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, sandboxing, isolation, security, kernel, open-source]
---

nono is a capability-based sandbox CLI and SDK family from nolabs-ai, the team behind Sigstore, that sandboxes an AI agent session at the kernel level and, distinctively, launches each delegated tool the agent calls under its own command sandbox with separate filesystem, network, and credential policy.

**nono's design point is that the agent's session sandbox is not enough: each delegated tool gets its own sandbox, so git sees only the repo and git config, gh receives a token through a credential proxy scoped to selected API methods and paths, and the agent can widen none of it from inside its session.**

## What it is

A Rust core with an installable CLI (curl script, Homebrew, Nix flake) plus Go, TypeScript, and Python SDKs over FFI, so the same policies can gate an agent harness or an application's own LLM calls.
The session sandbox uses kernel primitives, and the broker wraps each controlled tool in a command policy of its own: the tool does not inherit the session's broad grants, working-directory access, raw credential paths, or network access unless its profile says so.
Profiles can chain policies (git may call ssh under a chained policy while direct ssh from the agent stays denied) and route credentials through an L7-filtering proxy that enforces which API methods and paths a token may touch.
The project also advertises an immutable cryptographic audit chain and atomic rollback, and the registry namespace moved from `always-further` to `nolabs-ai` in the run-up to 1.0.
Apache-2.0, built by the Sigstore team, with an OpenSSF Best Practices badge on the README.
The README carried testimonials from staff and principal security engineers at Datadog and Okta when this note was created and no longer does as of 2026-12-05, so no named user is on a record I can cite.

## Status

Fast-growing with no Hacker News help: 4,519 stars, 302 open issues and PRs, pushed 2026-12-16, created 2026-01-31; open issues and PRs at 317 as of 2026-11-25, 312 as of 2026-12-02, 317 again as of 2026-12-04, 326 as of 2026-12-05, 332 as of 2026-12-10, 340 as of 2026-12-12, 352 as of 2026-12-15, and 350 as of 2026-12-17 (280 issues only by the search API).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=nolabs-ai/nono&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=nolabs-ai/nono&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=nolabs-ai/nono&type=date&legend=top-left" />
</picture>

The release train is active and pre-1.0: v0.77.0 on 2026-09-11, v0.78.0 on 2026-09-16, v0.79.0 on 2026-09-30, v0.80.0 on 2026-10-13 (SHA-256 executable pinning in command policies, per-command aws_auth, command-level macOS keychain grants, and NEPs for a Windows enforcement backend and for invocation-scoped commands), and v0.81.0 on 2026-10-29, published with three new advisories (apply_seccomp() not working, an io_uring bypass of the af_unix pathname remediation, and a TLS-proxy crash that silently dropped the audit trail), with the README carrying an APIs-are-stabilizing note ahead of a 1.0. v0.82.0, the stable cut of the post-v0.81.0 train, followed on 2026-11-14: proxy audit events recorded live to the audit log, NEP-0010 session terminal recording shipped as a feature (approval elevation for AF_UNIX pathname sockets, unix-socket webhook transport and network approvals in `nono proxy`, approvals for allow_domain endpoints), the plain-HTTP forward path reaching parity with CONNECT (endpoint-rule enforcement and network approval), `nono login` and `nono logout`, a breaking CLI unification behind automatic enrollment, aws_auth route matching of AWS operations in endpoint_policy plus signing-profile selection by placeholder access key ID and request-host region derivation for wildcard upstreams, phantom_format for custom credentials, macOS process-exec scoped to the read set, and fixes for exact-file directory bypasses and the nono user's home directory in Docker.
v0.83.0 followed on 2026-12-03, the stable cut of the post-v0.82.0 train described below: Linux mount namespace isolation with host IPC masking, opt-in session authentication on internal sockets (the fix for the sixteenth advisory), NEP-0011 proposing a macOS Endpoint Security gate, the signed-policy enforcement and self-contained file-bundle verification, the approval, proxy, and platform fixes, and the breaking EndpointPath normalization.
The project's coordinated-disclosure record is now its own evidence base: sixteen advisories published as of 2026-12-04, fifteen between 2026-05-17 and 2026-10-29 and re-checked at fifteen with nothing new on 2026-12-02, plus a low-severity cross-sandbox use of unauthenticated named supervisor sockets published 2026-12-03, including CVE-2026-47128 (a Linux sandbox escape through the user systemd D-Bus socket via `systemd-run --user`, disclosed in May), four high-severity bypasses (seccomp BPF filters missing legacy x86_64 syscall ABIs, io_uring bypassing the af_unix remediation, endpoint-policy enforcement wrongly authorizing paths, and the tool-sandbox shim falling through to nono's own CLI), and hostname-normalization bypasses of host deny lists.
A seventeenth advisory followed on 2026-12-04: a high-severity seccomp notification race that bypasses Linux network and Unix socket policies, because the supervisor reads the socket address from the sandboxed process's memory and a second thread can change that memory before the kernel resumes the system call, affecting nono before 0.83.0 with 0.83.0 the patched version and no CVE assigned as of 2026-12-05.
The post-v0.82.0 train continued on main through 2026-11-20, all of it shipped in v0.83.0: platform-enforced signed policy at session startup and verification of self-contained signed file bundles (11-18 and 11-19), http-streamable MCP forwarding through the proxy, pending non-interactive approval queries announced by the CLI, musl ioctl support, .jsonc profile siblings resolved, agent TUIs preserved during remote approvals, and read-path fixes for mise state and Debian version files.
The train continued through 2026-11-23: a TypeSafe API endpoint for network policy, proxied commands run in the session network namespace, a breaking proxy refactor storing endpoint rule paths normalized through EndpointPath, and platform enrollment and audit delivery fixes.
The train ran on through 2026-12-02: file-open approvals resolved concurrently on Linux, command-backed token stores for OAuth, ambiguous paths allowed for catch-all endpoint rules, advisory platform inheritance resolved with a local profile allowed to extend the assigned profile in advisory mode, explicit empty bodies preserved during TLS interception, the proxy's single header line limit raised to 32 KiB, operations documentation and Kubernetes manifests, device identity preserved across unenrollment, command-only route hosts kept out of the session allowlist, a configurable remote approval view, a profile's `CLAUDE_CONFIG_DIR` kept for Claude Code profiles, and listed non-token paths forwarded on capture hosts.
Main carried only the release chores through 2026-12-03, so nothing sat unreleased past v0.83.0 as of 2026-12-04; the train resumed on 2026-12-08: platform profile selection with `@platform/<selector>`, local registry packs supported in advisory policy layers, signed remote session stops, bracketed IPv6 loopback recognized in open_urls gates, a once-only warning when the network audit buffer overflows, NEP-0012 proposing workload federation, and NEP-0013 proposing the post-quantum transition, with the advisory index re-read at seventeen advisories, nothing new since 2026-12-04, as of 2026-12-10.
The train ran on through 2026-12-11, unreleased past v0.83.0: platform errors explaining session stops and launch blocks and naming unavailable selectors, an assigned profile run directly with --profile @platform, and single-use workload enrolment covered by tests, with the advisory index re-read at seventeen advisories, nothing new since 2026-12-04, as of 2026-12-12, and the repository pushed 2026-12-12.
The train advanced on 2026-12-14 (provider network narrowing made explicit and OAuth capture enforced in the CLI and proxy), with the advisory index re-read at seventeen advisories and nothing new since 2026-12-04 as of 2026-12-15 (the API record's newest publication still 2026-12-04), open issues and PRs at 352 (278 issues only by the search API), and the repository pushed 2026-12-14.
Main still ends at the 2026-12-03 release chores as of 2026-12-05, the later push being branch activity.

v0.84.0 shipped 2026-12-16 12:47 UTC as the newest release, the stable cut of the post-v0.83.0 train recorded above (platform profile selection with `@platform/<selector>`, local registry packs in advisory policy layers, signed remote session stops, bracketed IPv6 loopback in open_urls gates, and the provider network narrowing with OAuth capture enforced) plus the supervisor line landing: host-side supervisor decision primitives, the NEP-0007 split supervisor's guest and host sides, the host-side credential proxy for host-supervised guests, and `unenroll --purge-local` for switching platforms, with the advisory index re-read at seventeen advisories, nothing new since 2026-12-04, as of 2026-12-17, open issues and PRs moving from 352 to 350 (280 issues only by the search API), and the repository pushed 2026-12-16.

The train continued through 2026-12-21, unreleased past v0.84.0: the TLS stack migrated to AWS-LC with the direct rustls regression dropped, the routine-rust and routine-actions dependency groups bumped across their directories, jsonschema advanced to 0.66.1, and release-crate color output disabled in CI lookups, with the advisory index re-read at seventeen advisories, nothing new since 2026-12-04, as of 2026-12-22, open issues and PRs moving from 350 to 356 (287 issues only by the search API), and the repository pushed 2026-12-21.
No default-branch commit followed through 2026-12-25: the advisory index re-read at seventeen advisories with nothing new since 2026-12-04, 291 open issues by the search API as of 2026-12-25 (the repository API's 365 counting pull requests), v0.84.0 still the newest release, and the repository pushed 2026-12-24 (branch activity).

**Hacker News never embraced it: four submissions between 2026-02-01 and 2026-02-04 drew 4, 1, and 2 points, an August resubmission drew 3, and the stars grew without a front-page thread, so the evidence base is the repo, the docs, and the advisory record rather than public debate, with the enterprise testimonials the README once carried gone as of 2026-12-05.**

## Strengths

- The finest-grained policy model in this category: per-tool command sandboxes with chained policies, rather than one blanket agent sandbox.
- The credential proxy answers key exfiltration per endpoint, which is stricter than vaults that inject a whole key.
- Credible security pedigree (the Sigstore team) plus an OpenSSF badge and a stated audit chain.
- SDK surface (Go, TypeScript, Python, Rust core) means the policies are callable from product code, not just a terminal.

## Cautions

- Pre-1.0 with an explicit API-change warning, and the namespace migration (`always-further` to `nolabs-ai`) is churn early adopters must handle.
- Kernel-primitive isolation shares the host kernel; there is no VM or gVisor tier, so a kernel exploit is out of scope for this boundary, and the advisory record shows that ceiling has been reached in practice, most plainly by the D-Bus sandbox escape.
- No independent audit or adversarial write-up exists that I could find, the HN footprint is four near-zero threads, and the self-published advisory record (seventeen advisories in seven months, five of them high severity) is disclosure evidence, not an audit.
- The marketing register on the README ("pioneered the zero-latency, zero-setup agent sandbox", "copied by many") is self-assessment, not evidence.

## Pricing

Free and open source under Apache-2.0, no paid tiers or hosted offering found as of 2026-10-07.

## Compared to

- [OpenShell](../openshell/index.md): NVIDIA's runtime adds container and MicroVM boundaries and holds model keys at an inference proxy; nono stays at kernel primitives but scopes every tool's credentials per endpoint, so choose OpenShell for VM strength, nono for delegation control.
- [Drop](../drop/index.md): the namespace wrapper that keeps your host distribution with no per-tool brokering; simpler, and its threat model stops at the session boundary.
- [Fence](../fence/index.md): the other OS-primitives CLI; Fence applies one policy per invocation, while nono brokers each delegated tool separately and proxies its credentials.

## Bottom line

**Recommended for engineers whose main fear is the agent misusing the tools it delegates to, and who want per-tool, per-endpoint credential policy from a team with a security track record.**
Not for anyone who needs VM-grade boundaries today or an externally audited 1.0.

## Changes

- 2026-10-07 - Created from the entrant-resolution run, profiling the Sigstore team's per-command sandbox broker with its credential proxy and the no-HN-growth finding.
- 2026-10-13 - Recorded v0.80.0 (2026-10-13, SHA-256 executable pinning in command policies, per-command aws_auth, command-level macOS keychain grants, and NEPs for a Windows enforcement backend and invocation-scoped commands), with counts refreshed (4,481 stars, pushed 2026-10-13).
- 2026-10-17 - Fixed the star-history picture block, whose light-scheme source and fallback carried the dark theme parameter (push of 2026-10-16 checked: no release since v0.80.0, nothing material).
- 2026-10-26 - Rotation re-verification: every cited URL re-fetched and alive (repository, docs site, the release record, the 4-point Show HN); v0.80.0 still the newest release with the post-release train on proxy fixes (407 for unauthenticated CONNECT, supervised connect ports, audit-path redaction), and open issues and PRs refreshed from 249 to 275.
- 2026-11-01 - Recorded v0.81.0 (2026-10-29, published with the apply_seccomp(), io_uring af_unix, and TLS-proxy audit-trail advisories) and the project's coordinated-disclosure record (fifteen advisories between 2026-05-17 and 2026-10-29, including the CVE-2026-47128 D-Bus systemd-run sandbox escape and four high-severity bypasses), added to Status and Cautions with the advisory index added to References, and open issues and PRs at 289 with the repository pushed 2026-10-31.
- 2026-11-07 - The post-release train advanced through 2026-11-06 (endpoint-rule enforcement and network approval on plain-HTTP forward requests, nono login and logout commands, NEP 0010 for session terminal capture, exact-file directory bypass and Docker home-directory fixes), the advisory record re-checked at fifteen with nothing new, open issues and PRs at 300, and the repository pushed 2026-11-06; v0.81.0 remains the newest release.
- 2026-11-12 - Volatile refresh: the post-release train advanced through 2026-11-11 (a breaking CLI unification with automatic enrollment, credential-capture diagnostics, and allow-domain normalization), the advisory record re-checked at fifteen with nothing new, open issues and PRs at 299, and the repository pushed 2026-11-11; v0.81.0 remains the newest release.
- 2026-11-14 - Volatile refresh: the v0.82.0 tag cut on main on 2026-11-13 with no published GitHub release object as of 2026-11-14, so v0.81.0 remains the newest published release, and open issues and PRs at 302.
- 2026-11-15 - Recorded v0.82.0 (published 2026-11-14, the stable cut of the post-v0.81.0 train: live proxy audit events, NEP-0010 session terminal recording shipped, approval elevation for AF_UNIX sockets, unix-socket webhook approvals in `nono proxy`, allow_domain approvals, plain-HTTP forward parity, login and logout, the breaking CLI unification, aws_auth endpoint_policy matching with signing-profile and region derivation, phantom_format custom credentials, macOS process-exec scoping, and the bypass fixes), with the advisory record re-checked at fifteen and open issues and PRs at 304.
- 2026-11-21 - Volatile refresh: the post-release train advanced through 2026-11-20 (signed policy enforced at session startup, self-contained signed file bundles verified, http-streamable MCP forwarding, pending non-interactive approval queries announced, musl ioctl and .jsonc-profile fixes, TUI preservation during remote approvals), v0.82.0 still the newest release, the advisory record re-checked at fifteen with nothing new, open issues and PRs moving from 304 to 308, with the repository pushed 2026-11-20.
- 2026-11-25 - Volatile refresh: the post-release train advanced through 2026-11-23 (a TypeSafe API endpoint for network policy, proxied commands run in the session network namespace, the breaking proxy refactor normalizing endpoint rule paths through EndpointPath, and platform enrollment and audit delivery fixes), v0.82.0 still the newest release, open issues and PRs moving from 308 to 317, with the repository pushed 2026-11-25.
- 2026-12-02 - Rotation re-verification: every cited URL re-fetched and alive (repository, docs site, the release record, the advisory index, the 4-point Show HN); the post-release train advanced through 2026-12-01 (concurrent file-open approvals on Linux, command-backed OAuth token stores, catch-all endpoint rules on ambiguous paths, advisory platform inheritance and local-profile extension, empty bodies preserved in TLS interception, the 32 KiB header line limit, operations docs and Kubernetes manifests, device identity across unenrollment), v0.82.0 still the newest release, the advisory record re-checked at fifteen with nothing new, open issues and PRs moving from 317 to 312, with the repository pushed 2026-12-01, and the releases reference line extended to v0.82.0.
- 2026-12-04 - Rotation re-verification: every cited URL re-fetched and alive (repository, docs site, the release record, the advisory index, the 4-point Show HN); recorded v0.83.0 (published 2026-12-03, the stable cut of the post-v0.82.0 train: Linux mount namespace isolation with host IPC masking, opt-in session authentication on internal sockets, NEP-0011 for a macOS Endpoint Security gate, and the signed-policy, approval, proxy, and platform work recorded in Status), a sixteenth advisory published 2026-12-03 (low severity, unauthenticated named supervisor sockets allowing cross-sandbox use), nothing unreleased past the cut, and open issues and PRs moving from 312 to 317, with the repository pushed 2026-12-03.
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched and alive (repository, docs site, the release record, the advisory index now at seventeen, the 4-point Show HN); recorded the seventeenth advisory (published 2026-12-04, high severity: a seccomp notification race bypassing Linux network and Unix socket policies on nono before 0.83.0, patched in 0.83.0, no CVE assigned as of 2026-12-05), main still ending at the 2026-12-03 release chores with the 2026-12-05 push being branch activity, and open issues and PRs at 326 as of 2026-12-05; the README read line by line keeps the OpenSSF badge and the pre-1.0 API note but no longer carries the Datadog and Okta testimonials or the namespace-migration notice, so the What-it-is sentence, the Hacker News sentence, and the repository reference line were corrected.
- 2026-12-08 - Volatile refresh: the unreleased train advanced through 2026-12-08 (a CLI fix waiting for platform confirmation before showing the approval view, plus dependency bumps) with v0.83.0 still the newest tag and release, the advisory count holding at seventeen with the newest on 2026-12-04, and the repository pushed 2026-12-08.

- 2026-12-10 - Volatile refresh: the post-v0.83.0 train resumed on 2026-12-08 (platform profile selectors, local registry packs in advisory policy layers, signed remote session stops, IPv6 loopback in open_urls gates, NEP-0012 workload federation, and NEP-0013 post-quantum transition), the advisory index re-read at seventeen with nothing new, open issues and PRs at 332, and the repository pushed 2026-12-09.

- 2026-12-12 - Volatile refresh: the unreleased train advanced through 2026-12-11 (platform errors explaining session stops and launch blocks and naming unavailable selectors, --profile @platform direct runs, single-use workload enrolment tests), the advisory index re-read at seventeen advisories with nothing new since 2026-12-04, open issues and PRs at 340, and the repository pushed 2026-12-12.
- 2026-12-15 - Volatile refresh: the unreleased train advanced on 2026-12-14 (provider network narrowing made explicit and OAuth capture enforced in the CLI and proxy), the advisory index re-read at seventeen advisories with nothing new since 2026-12-04 (the API record's newest publication still 2026-12-04), open issues and PRs moving from 340 to 352 (278 issues only by the search API), with the repository pushed 2026-12-14.
- 2026-12-17 - Recorded the v0.84.0 release (published 2026-12-16 12:47 UTC, the stable cut of the post-v0.83.0 train plus the NEP-0007 split supervisor landing with its host-side decision primitives and credential proxy, and unenroll --purge-local), the advisory index re-read at seventeen advisories with nothing new since 2026-12-04, open issues and PRs moving from 352 to 350 (280 issues only by the search API), with the repository pushed 2026-12-16.
- 2026-12-22 - Rotation re-verification: every cited URL re-fetched and alive (repository, docs site, the release record, the advisory index re-read at seventeen with nothing new since 2026-12-04, the 4-point Show HN; the api.github.com URLs answered the unauthenticated rate limit and were re-read through the authenticated path); the unreleased train advanced through 2026-12-21 (TLS migrated to AWS-LC, the routine-rust and routine-actions group bumps), open issues and PRs moving from 350 to 356 (287 issues only by the search API), with the repository pushed 2026-12-21; v0.84.0 still the newest release.
- 2026-12-25 - Volatile refresh: no default-branch commit past the 2026-12-21 batch, the advisory index re-read at seventeen advisories with nothing new since 2026-12-04 (the REST endpoint counting seventeen), 291 open issues by the search API as of 2026-12-25 (the repository API's 365 counting pull requests), v0.84.0 still the newest release, with the repository pushed 2026-12-24 (branch activity).

- 2026-12-30 - Rotation re-verification: every cited URL re-fetched and alive (the repository, the docs site, the release record, the advisory index re-read at seventeen advisories with nothing new since 2026-12-04 (the REST endpoint counting seventeen), the 4-point Show HN); no default-branch commit past the 2026-12-21 batch while the repository push date moved to 2026-12-28 (a repository-level push with no default-branch commit behind it), v0.84.0 still the newest release.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [OpenShell](../openshell/index.md) - the VM-backed policy runtime with the model-key proxy
- [Fence](../fence/index.md) - the invocation-level sibling using the same OS primitives
- [Drop](../drop/index.md) - the session-scoped namespace alternative

## References

- https://github.com/nolabs-ai/nono - repository, mechanism, OpenSSF badge, and pre-1.0 API note; the testimonials and namespace-migration notice it carried at creation are gone as of 2026-12-05, the README's last change being its 2026-10-16 introduction rewrite
- https://docs.nono.sh/ - the CLI, Rust core, and Go/TypeScript/Python SDK surface
- https://api.github.com/repos/nolabs-ai/nono - stars, open issues, creation and push dates as of 2026-10-07
- https://api.github.com/repos/nolabs-ai/nono/releases - the v0.77.0 through v0.83.0 release record
- https://github.com/nolabs-ai/nono/security/advisories - the coordinated-disclosure record: seventeen advisories with severities and dates, the critical source
- https://hn.algolia.com/api/v1/items/46849615 - the 4-point Show HN of 2026-02-01, the largest of four near-zero threads
