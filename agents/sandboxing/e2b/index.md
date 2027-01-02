---
title: E2B
created: 2026-10-06
updated: 2027-01-02
readability: 3
audience_notes: >
  Engineers choosing where agent code execution runs, comparing the hosted sandbox API against the self-hosted platforms.
  Assumes you know what Firecracker, per-second billing, and a base-URL-compatible SDK are.
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, sandboxing, microvm, firecracker, hosted-api, isolation, security]
---

E2B is the hosted sandbox API that gives each agent session an isolated Firecracker microVM with its own kernel, created through Python or JavaScript SDK calls and billed per second, and it is the interface the self-hosted members of this category advertise compatibility with.

**E2B is this category's compatibility baseline rather than a competitor on mechanism, and its 2026 move, open-sourcing the runtime behind its cloud, turns the hosted-versus-self-hosted comparison into a choice of whose operator you run.**

## What it is

A cloud service plus SDKs where `Sandbox.create()` returns a full Linux machine: shell, filesystem, network, ports exposed as HTTPS sandbox URLs, and an optional desktop, usable from any model provider or agent framework.
Every sandbox is a hardware-isolated Firecracker microVM booted by resuming a pre-booted snapshot, with memory pages served lazily through userfaultfd, so fresh creates, resumes, and forks of up to 100 copies take the same fast path.
Egress is governed per sandbox through nftables with SNI/Host-inspecting domain allow and deny lists, and secrets stay in a vault that injects them at the egress proxy, so values never enter the sandbox filesystem.
The cloud is SOC 2 Type II compliant with US, EU, and APAC regions; enterprise teams get BYOC on AWS, GCP, or Azure, a private-cloud control plane is in development, and E2B Embed is an Apache-2.0 single-node package (Docker Compose, Terraform, Kubernetes) that runs the whole stack on one x86-64 KVM Linux machine.

## Status

**Active.**
Pushed 2026-12-29 (branch activity, no default-branch commit past the 2026-12-23 release cut).
Latest release @e2b/python-sdk@2.68.1, published 2026-12-23, with @e2b/acp-python@0.1.5 the newest release object.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=e2b-dev/E2B&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=e2b-dev/E2B&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=e2b-dev/E2B&type=date&legend=top-left" />
</picture>

## Strengths

- Hardware isolation by default on the hosted path, one Firecracker microVM per sandbox, where most self-hosted platforms make you opt into the hard boundary.
- The snapshot-resume design is the fastest provisioning story in the category and the thing every compatibility claim tests against.
- The credential vault at the egress proxy is the same design OpenShell and CubeSandbox advertise, operated for you instead of by you.
- Broadest framework reach: it is the sandbox adapters target and the API self-hosted platforms reimplement, so examples and skills transfer.

## Cautions

- Per-second usage billing scales with agent appetite, the default sandbox is 2 vCPU and 4 GiB, and concurrency caps arrive fast: Hobby 10, Pro 100 before the $500 and $1,000 add-on tiers (as of 2026-11-25).
- CPU-only, no GPU sandboxes, so RL and eval workloads needing GPUs go elsewhere.
- The hosted tier is a dependency on one vendor's uptime and regions, and Enterprise starts at a $2,000 monthly commit as of 2026-12-08.
- No independent audit of the boundary itself exists; SOC 2 covers process, and the runtime's operational record outside E2B's own fleet is short.

## Pricing

Hobby: free, one-time $100 usage credits, 10 concurrent sandboxes (as of 2026-11-25), 1-hour sessions, 10 GiB storage included.
Pro: $150 per month plus usage, 100 concurrent, 24-hour sessions, 20 GiB storage; concurrency raises through per-pack Extra concurrency add-ons at $500 per +500 pack, stacking to 1,100, and SSO is an add-on at $300 per month on Pro (as of 2026-12-25, the named Pro+ and Pro++ tiers replaced).
Enterprise: custom, starting at a $2,000 monthly commit with 500 concurrent sandboxes included and 1,000 concurrent at a $3,000 commit (as of 2026-12-08; the minimum was $3,000 as of 2026-11-25), plus BYOC.
Published usage rates as of 2026-12-08, unchanged since the 2026-10-11 reading: $0.000014 per vCPU-second and $0.0000045 per GiB-second, storage included free; sandboxes configure 1 to 8 vCPU and 1 to 8 GiB, CPU-only.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-06 | Hobby / Pro / Pro+ / Pro++ / Enterprise | Baseline: Hobby free with $100 one-time credits; Pro $150 per month plus usage at $0.000014 per vCPU-second and $0.0000045 per GiB-second; Pro+ $650 and Pro++ $1,150 concurrency add-ons; Enterprise $3,000 monthly minimum. | [E2B pricing](https://e2b.dev/pricing) |
| 2026-11-25 | Hobby / Pro+ / Pro++ | Hobby concurrency 20 -> 10; Pro+ add-on $650 -> $500 per month (600 concurrent); Pro++ add-on $1,150 -> $1,000 per month (1,100 concurrent); Pro $150, the usage rates, and the Enterprise $3,000 monthly minimum unchanged. First read on 2026-11-25, after the unchanged 2026-11-07 check. | [E2B pricing](https://e2b.dev/pricing) |
| 2026-12-04 | Enterprise | Monthly minimum $3,000 -> $2,000 (500 concurrent included, 1,000 concurrent at a $3,000 commit); Hobby, Pro, both concurrency add-ons, and the usage rates unchanged. First read on 2026-12-04, after the unchanged 2026-11-29 check. | [E2B pricing](https://e2b.dev/pricing) |
| 2026-12-25 | Pro add-ons | The named Pro+ ($500 per month, 600 concurrent) and Pro++ ($1,000 per month, 1,100 concurrent) concurrency add-ons replaced by per-pack Extra concurrency pricing ($500 per +500 pack, stacking to 1,100) beside a new SSO add-on at $300 per month on Pro; Hobby, Pro $150, the Enterprise $2,000 monthly minimum (the estimator data carrying both the 2000 and 3000 commit steps), and both usage rates unchanged. First read on 2026-12-25. | [E2B pricing](https://e2b.dev/pricing) |

## Compared to

- [CubeSandbox](../cubesandbox/index.md): the self-hosted E2B-compatible microVM service; choose it when data residency or sustained volume beats operating a KVM fleet, E2B when zero operations matters.
- [Agent Sandbox](../agent-sandbox/index.md): the Kubernetes orchestrator for the fleet you would otherwise rent; complementary, since agent-sandbox still needs you to run the cluster.
- Modal sandboxes and other hosted APIs: E2B's difference is the agent-native surface (desktop sandboxes, pause and fork, sandbox URLs) and being the API others target for compatibility.

## Bottom line

**Recommended for teams that want hardware-isolated agent execution with no infrastructure and can absorb usage-based billing; it remains the interface the rest of the category codes against.**
Not for GPU workloads, for $0-marginal-cost fleet scale, or for anyone unwilling to let a vendor operate the execution floor.

## Changes

- 2026-10-06 - Created, resolving the standing queue question after E2B served as the comparison baseline in four member notes without a note of its own; prices and counts as of 2026-10-06.
- 2026-10-07 - Added the e2b-dev/E2B star history chart to the Status section.
- 2026-10-10 - Recorded the SDK train moving to 2.55.x (e2b@2.55.0 and @e2b/python-sdk@2.55.1 on 2026-10-09, PyPI now 2.55.1), and refreshed counts (SDK repo 14,265 stars, runtime repo 1,702 stars).
- 2026-10-13 - Recorded the 2.56.0 release of 2026-10-13 opening the next SDK train (Node.js 22 minimum, undici 8 only, the in-flight request caps and their env vars removed), with PyPI at 2.56.0 and counts refreshed (SDK repo 14,324 stars, runtime repo 1,712 stars).
- 2026-10-23 - Recorded the train advancing to 2.59.0 (2.57.0 and 2.58.0 on 2026-10-20: a tls egress-proxy option and streaming stdin/PTY input handles; 2.59.0 on 2026-10-22: per-sandbox DNS server allowlists in the egress firewall, the apiUrl and sandboxUrl options and their env vars deprecated ahead of next-major removal, and unified sandbox domain endpoints), with PyPI at 2.59.0.
- 2026-10-27 - Recorded 2.60.0 and 2.61.0 (both 2026-10-26: the Should-Retry-header retry rework, the undici 8.12.2 bump fixing CVE-2026-109869, a high-severity denial of service via unhandled error on excessive content-encodings, and the Sandbox.create idempotencyKey option), with PyPI at 2.61.0.
- 2026-11-01 - Recorded 2.62.0 (2026-10-28, the retainOutput command option skipping in-memory output buffering and streaming files.write over async byte iterables, cut across the JS and Python SDKs, the code-interpreter package, and the CLI), PyPI at 2.62.0, the pricing page re-checked unchanged at the baseline rates, and the repository pushed 2026-10-30.
- 2026-11-07 - Recorded 2.63.0 (2026-11-04, the strict pause option that refuses while the guest agent is unresponsive, marks envdUnresponsiveAtPause, and makes non-reboot resume throw a typed guest-unresponsive error) and the 2026-11-03 HTTP/1.1 file-transfer patches (uploads and downloads moved off undici's HTTP/2 dispatchers after too_many_data_frames failures), PyPI at 2.63.0, the pricing page re-checked unchanged as of 2026-11-07, and the repository pushed 2026-11-06.
- 2026-11-12 - Volatile refresh: PyPI and the release record hold at 2.63.0 while the post-release train through 2026-11-11 is CLI tooling (zod input validation, a generated CLI reference, commander v15 with typed commands), unreleased, with the repository pushed 2026-11-12.
- 2026-11-14 - Recorded 2.64.0 (2026-11-13, the stable cut of the CLI-tooling train plus template management on the SDK with `Template.list()` and `Template.delete()`, resizable `maxCpuCount` templates, OAuth access-token authentication through an `Authorization` header with the `X-Team-ID` selector, the `commands.run` shell option, and the ConnectRPC ^2.3.0 bump, cut across the JS and Python SDKs, the CLI, the code-interpreter package, and dockerfile-utils), PyPI at 2.64.0, and the repository pushed 2026-11-14.
- 2026-11-25 - Recorded the pricing page's repricing (Hobby concurrency 20 to 10, the Pro+ add-on $650 to $500, the Pro++ add-on $1,150 to $1,000, with Pro, the usage rates, and the Enterprise minimum unchanged) with a Price history row, the unreleased `Template.getInfo` and `Template.listBuilds` SDK addition merged 2026-11-18, PyPI and npm holding at 2.64.0 as of 2026-11-25, and the runtime repository pushed 2026-11-24; rotation re-verification with every cited URL re-fetched.
- 2026-11-29 - Volatile refresh for the SDK train moving: 2.65.0 and 2.66.0 both shipped on 2026-11-26 (PyPI at 2.66.0 as of 2026-11-29, the GitHub release train at @e2b/python-sdk@2.66.0) carrying resizable memory and CPU on `Sandbox.create` and the CLI's multi-port `sandbox port-forward`, with the `exposeLocalhostPorts` network option and paused-sandbox retention merged on 2026-11-27 after the cut and unreleased, and the pricing page re-read unchanged from the 2026-11-25 repricing (Hobby free at 10 concurrent sandboxes, Pro $150 a month).
- 2026-12-02 - Volatile refresh for the SDK train moving: 2.67.0 and 2.67.1 on 2026-11-30 (PyPI at 2.67.1 as of 2026-12-02) with the exposeLocalhostPorts network option and paused sandbox retention, then the pyqwest 0.15 upgrade restoring HTTP/2 file reads, the CLI at 2.26.1 and the code-interpreter package at 2.11.14, and the pricing page re-read unchanged from the 2026-11-25 repricing (Hobby free at 10 concurrent sandboxes, Pro $150 a month), with the repository pushed 2026-12-02.
- 2026-12-04 - Recorded the Enterprise floor moving from a $3,000 to a $2,000 monthly commit (500 concurrent included, 1,000 concurrent at a $3,000 commit) with a Price history row, and volatile refresh: no release since the 2026-11-30 cuts through 2026-12-04, main carrying only bot and version commits through 2026-12-02 with the repository pushed 2026-12-03 and the runtime repository 2026-12-04, PyPI at 2.67.1 and the CLI at 2.26.1, the 2.11.14 figure clarified as the Python code-interpreter package against the JavaScript package's 2.9.1, and the pricing page re-read with the Enterprise floor moved from a $3,000 to a $2,000 monthly commit (500 concurrent included, 1,000 concurrent at a $3,000 commit) while Hobby, Pro, both concurrency add-ons, and the usage rates held, seeding a Price history row; the stale PyPI reference description brought from 2.66.0 to 2.67.1.
- 2026-12-08 - Volatile refresh: main moved with six commits on 2026-12-04 and 2026-12-07 (the SDK lifecycle onTimeout optional and defaulting to kill, built-in replacements for compare-versions in the JavaScript SDK and for statuses and async-listen in the CLI, and scheduled dependency updates) with the repository pushed 2026-12-07, and the pricing page's embedded plan data re-read with Hobby 10, Pro 100, Pro+ 600, and Pro++ 1,100 concurrent at $150, $500, and $1,000 per month and the Enterprise minimum at $2,000 with 500 concurrent included, all unchanged, so no price history row.
- 2026-12-08 - Volatile refresh, continuation: PyPI at 2.67.1, the CLI at 2.26.1, the Python code-interpreter package at 2.11.14, and the JavaScript package at 2.9.1 re-read as of 2026-12-08 with no release since the 2026-11-30 cuts, the pricing page re-read with every plan figure, concurrency tier, Enterprise commit step, and published usage rate unchanged so no Price history row; corrected the Cautions line still naming a $3,000 Enterprise minimum after the 2026-12-04 move to $2,000, and corrected the post-cut main reading, the 2026-12-02 batch being dependency CVE fixes, the openapi-fetch replacement, and an empty-body error fix rather than bot and version commits alone, with the unreachable HEAD check drop of 2026-12-07 added.
- 2026-12-09 - Volatile refresh: the unreleased train advanced through 2026-12-09 (a devin-bot SDK commit taking SecretInfo in Secret.fill with randomized placeholder support, and a maintainer Desktop commit with faster clicks and key/coordinate fixes), no release after the 2026-11-30 cuts, with the repository pushed 2026-12-09.
- 2026-12-12 - Rotation re-verification: every cited URL re-fetched and alive (product site, docs, pricing, both repositories, the PyPI and npm records, the Series A post, both HN threads); PyPI holding at 2.67.1, the CLI at 2.26.1, the Python code-interpreter package at 2.11.14, and the JavaScript package at 2.9.1 with no release after the 2026-11-30 cuts, three more js-sdk commits recorded on 2026-12-09 (proxy-routed Template.build uploads with a fail-closed path, Jco execution on engines without Unicode property escapes, Bun support), and the pricing page re-read holding every recorded figure (Hobby 10, Pro $150 at 100 concurrent, Pro+ $500 at 600, Pro++ $1,000 at 1,100, the Enterprise floor at $2,000 with 500 included and $3,000 at 1,000, both usage rates), so no Price history row.
- 2026-12-14 - Volatile refresh: no release after the 2026-11-30 cuts and main's newest commit still the 2026-12-09 js-sdk batch, with the repository pushed 2026-12-14 and no default-branch commit past it, and the pricing page re-read holding every recorded figure (Hobby 10 concurrent with $100 credits, Pro $150 at 100, Pro+ $500 at 600, Pro++ $1,000 at 1,100, the Enterprise floor at $2,000 with 500 included, and both usage rates), the embedded estimator object absent from the served HTML this read so the $3,000 concurrency step keeps its 2026-12-12 as-of, so no Price history row.
- 2026-12-15 - Volatile refresh: recorded the release train cut 2026-12-14 15:25 UTC (e2b@2.68.0 and @e2b/python-sdk@2.68.0 with @e2b/cli@2.26.2, @e2b/code-interpreter-python@2.11.15, @e2b/dockerfile-utils@0.1.3, the desktop packages, and @e2b/acp-python@0.1.4), hours after that day's read recorded no release, releasing the openapi-fetch replacement as a breaking ApiClient.api change with Bun proxy support and the EntryInfo symlink target type, PyPI and npm at 2.68.0, the CLI at 2.26.2, and the Python code-interpreter package at 2.11.15, and the pricing page re-read with caption and embedded estimator both present holding every recorded figure (the $2,000 floor, the 2,000-at-500 and 3,000-at-1,000 estimator steps, and both usage rates), so no Price history row.
- 2026-12-17 - Volatile refresh: main added two dependency commits past the 2026-12-14 release train (the python-sdk's packaging dependency replaced with a built-in envd Version, the connectrpc v0.14.0 and protobuf-py v0.7.0 upgrades), with the repository pushed 2026-12-16, and the pricing page re-read holding every recorded figure (Hobby 10 concurrent with the $100 credit, Pro $150 at 100 expandable to 1,100, Pro+ 600 and Pro++ 1,100 with the $500 and $1,000 add-ons, the Enterprise floor at $2,000 with 500 included, the SSO $300 and extra-concurrency $500 add-ons, and both usage rates), the caption present and the estimator's per-step object again absent from the fetched text so the $3,000-at-1,000 step keeps its 2026-12-12 as-of, so no Price history row.
- 2026-12-20 - Volatile refresh: no release after the 2026-12-14 cuts with PyPI holding at 2.68.0, and the pricing page re-read with every recorded figure standing in both the caption and the embedded estimator, so no Price history row.
- 2026-12-23 - Volatile refresh: main's one commit since the 2026-12-20 read a devin-ai-integration bot fix on 2026-12-22 (the python-sdk globbing template files with the dockerignore matcher and dropping the wcmatch dependency), e2b@2.68.0 still the newest release, with the repository pushed 2026-12-22.
- 2026-12-25 - Volatile refresh recording the patch train published 2026-12-23 19:30 UTC after that day's pass read e2b@2.68.0 newest (@e2b/acp-python@0.1.5 the newest release object, with @e2b/python-sdk@2.68.1 and @e2b/code-interpreter-python@2.11.16 in the same cut, main's commits the release chores and a python-sdk get_info symlink-type test fix) and the pricing re-read: the named Pro+ and Pro++ concurrency add-ons replaced by per-pack Extra concurrency at $500 per pack stacking to 1,100 with a new SSO add-on at $300 per month on Pro, recorded in Price history, with Hobby, Pro $150, the Enterprise $2,000 floor, and both usage rates unchanged and the repository pushed 2026-12-24 (branch activity past the 2026-12-23 release commit).
- 2026-12-27 - Volatile read: pushed_at moved to 2026-12-26 with no default-branch commit past 2026-12-25 (branch activity), the releases list still ending at @e2b/acp-python@0.1.5 (2026-12-23), and PyPI holding at 2.68.1.
- 2026-12-31 - Volatile check: the repository-level push moved to 2026-12-29 with no default-branch commit past the 2026-12-23 release cut (branch activity), the releases list still ending at @e2b/acp-python@0.1.5.

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [CubeSandbox](../cubesandbox/index.md) - the self-hosted drop-in for exactly this API
- [OpenShell](../openshell/index.md) - the workstation runtime with the same vault-at-proxy design
- [agent-sandbox](../agent-sandbox/index.md) - the Kubernetes path to the same fleet you would rent

## References

- https://e2b.dev - product model, deployment options, SOC 2, regions, Embed
- https://docs.e2b.dev/ - SDK surface, sandbox lifecycle, persistence semantics
- https://e2b.dev/pricing - plans, concurrency tiers, published usage rates as of 2026-12-08 (the Enterprise floor at a $2,000 monthly commit since the 2026-12-04 reading, after the 2026-11-25 repricing held on 2026-11-29)
- https://github.com/e2b-dev/E2B - SDK repository, license
- https://github.com/e2b-dev/runtime - the open-source runtime and the Embed single-node package
- https://pypi.org/pypi/e2b/json - the e2b package's current version, 2.68.1 as of 2026-12-27
- https://pypi.org/pypi/e2b-code-interpreter/json - the Python code-interpreter package's version, 2.11.16 as of 2026-12-25
