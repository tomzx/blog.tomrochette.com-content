---
artifact: article-plan
audience: software engineers who run static sites and know HTTP, cookies, and OAuth basics
status: draft
---

# Article Plan: Replacing giscus with a lightweight Cloudflare Worker for comments and reactions

## Core insight

giscus is the right default for a GitHub-hosted blog, but its GitHub Discussions backend fixes the reaction set, requires GitHub accounts, and cannot express anonymous reactions or per-reader limits, so a small Cloudflare Worker with D1 replaces it without adding a server to manage.

## Audience and calibration

The reader runs a static site, understands HTTP requests and cookies, and has seen an OAuth redirect before.
No prior Cloudflare Workers, D1, or Hugo template experience is assumed.
Tone: direct engineering write-up with concrete implementation details and first-hand failure notes.
Depth: explain the tradeoffs and data model, not every line of code.

## Format and length

Technical write-up, roughly 1,400 to 1,800 words, with one architecture diagram.

## Section outline

### Why giscus was no longer enough

- Claim: giscus inherits GitHub Discussions' fixed reaction enum, GitHub-only identity, and lack of anonymous reactions, which blocks the reaction behavior this blog needed.
- Evidence: [giscus](https://github.com/giscus/giscus), [GitHub ReactionContent](https://docs.github.com/en/graphql/reference/enums#reactioncontent), [giscus #65](https://github.com/giscus/giscus/issues/65), [giscus #1196](https://github.com/giscus/giscus/issues/1196), [giscus #862](https://github.com/giscus/giscus/issues/862).
- Visualization: none.

### A static site with a small same-site backend

- Claim: Hugo stays static on GitHub Pages; a Cloudflare Worker serves a small JSON API and stores comments and reactions in D1 on a hostname under the blog domain.
- Evidence: [Cloudflare Workers](https://developers.cloudflare.com/workers/), [Cloudflare D1](https://developers.cloudflare.com/d1/), the [comments worker source](https://github.com/tomzx/blog.tomrochette.com/tree/master/comments-worker).
- Visualization: Mermaid flowchart of browser, worker, D1, and OAuth providers.

### Sign-in with GitHub and Google without storing passwords

- Claim: the worker uses the OAuth authorization code flow, verifies a short-lived state cookie, exchanges the code server-side, and sets a signed HttpOnly session cookie; the custom domain matters because a `workers.dev` host would not share the blog's site for `SameSite=Lax` cookies.
- Evidence: [GitHub OAuth web flow](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps), [Google OAuth 2.0 web server flow](https://developers.google.com/identity/protocols/oauth2/web-server), [SameSite cookies explained](https://web.dev/articles/samesite-cookies-explained), [RFC 6749](https://www.rfc-editor.org/rfc/rfc6749).
- Visualization: none.

### Comments stay plain and owned by the reader

- Claim: comments are plain text in D1, rendered with `textContent`, and only the author can delete their own comment; the worker keeps no password database and derives the displayed user from the provider profile.
- Evidence: worker source and migration in the repository.
- Visualization: none.

### Anonymous reactions with one emoji per reader

- Claim: reactions require no account; the worker derives an HMAC fingerprint from Cloudflare's IP header, User-Agent, Accept-Language, and a localStorage visitor id, enforces one reaction per article with a unique index, replaces the reaction when the reader picks another emoji, and accepts any single emoji validated by Unicode properties and grapheme count.
- Evidence: worker source, migration `0002_single_reaction_per_fingerprint.sql`, and the worker README.
- Visualization: none.

### The bugs that only showed up in production

- Claim: the OAuth failure came from calling a detached Worker `fetch` as an object method, GitHub's token exchange is documented as form-encoded, the catch-all hid the cause until responses exposed details, and re-rendering the reaction bar on click detached the button and closed the picker.
- Evidence: first-hand implementation notes from this session; [GitHub OAuth web flow](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps).
- Visualization: none.

### When a backend is worth owning

- Claim: keep giscus when GitHub discussions and reactions are enough; own a small backend when the product needs anonymous reactions, arbitrary emoji, or provider choice, while accepting that a fingerprint is friction rather than a security boundary and that stateless logout does not revoke a copied cookie.
- Evidence: [giscus](https://github.com/giscus/giscus), [GitHub OAuth docs](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps), first-hand limitations of the implementation.
- Visualization: none.

## Opening and takeaway

- Hook: I replaced giscus on this blog with a Cloudflare Worker and D1 because GitHub's fixed reaction set and GitHub-only accounts could not support anonymous, arbitrary emoji reactions.
- Takeaway: a static blog can own a small comments and reactions backend without a server, as long as the developer understands the cookie, fingerprint, and moderation limits.

## Non-goals

- No full code walkthrough or Cloudflare deployment tutorial.
- No claim that server-side fingerprinting proves identity or stops determined abuse.
- No comparison of every hosted comment system.
- No announcement of a new library or product.
