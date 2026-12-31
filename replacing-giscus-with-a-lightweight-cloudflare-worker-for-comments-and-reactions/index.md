---
title: "Replacing giscus with a lightweight Cloudflare Worker for comments and reactions"
created: 2026-12-31
type: post
status: draft
tags: [blog, cloudflare, cloudflare-workers, d1, oauth, comments, reactions, software-engineering, fully-ai-generated, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Assumes a software engineer who runs a static site and knows HTTP, cookies, and OAuth basics. No prior Cloudflare Workers or D1 experience is required.
agent_sessions:
  - ses_d33010e24ffe7zcTnUnWv7QdMJ
---

giscus was a good default for my blog for years.
It made GitHub Discussions look like a comment section on a static site.
**But giscus inherits GitHub's data model, and that model cannot support anonymous reactions, arbitrary emoji, or rules such as one reaction per reader and article.**
So I replaced it with a small Cloudflare Worker, a D1 database, and a Hugo partial.

This post covers what giscus could not do and how the replacement works.

## Why giscus was no longer enough

[giscus](https://github.com/giscus/giscus) is a frontend over GitHub Discussions.
Comments live in a GitHub repository, and visitors sign in with GitHub to post them.
The repository documents reactions as part of the feature set, but the reaction choices come from GitHub's own [ReactionContent enum](https://docs.github.com/en/graphql/reference/enums#reactioncontent): `THUMBS_UP`, `THUMBS_DOWN`, `LAUGH`, `HOORAY`, `CONFUSED`, `HEART`, `ROCKET`, and `EYES`.

That fixed set is the first limit.
I wanted readers to pick any emoji without a deploy, such as a fire emoji for a post about a bug or a rocket for a launch.
GitHub's GraphQL API does not accept arbitrary strings for reactions.

The second limit is identity.
Every giscus reaction belongs to a GitHub account.
That excludes readers who do not have a GitHub account, and it means the site cannot offer a lightweight reaction for someone who has not signed in.
giscus has an open request for [anonymous comments](https://github.com/giscus/giscus/issues/65), and open requests around reaction layout and limits ([#1196](https://github.com/giscus/giscus/issues/1196), [#862](https://github.com/giscus/giscus/issues/862)).
The GitHub backend constrains what those requests can become.

The blog needed four behaviors that GitHub Discussions does not provide:

- Comments from GitHub or Google accounts.
- Anonymous emoji reactions with one reaction per reader and article.
- Any single emoji as a reaction.
- A remove action that lets a reader undo their reaction.

That list was enough to justify a small backend.

## A static site with a small same-site backend

The Hugo site still builds to static files and deploys to my own server.
The only new moving part is a Cloudflare Worker at `comments.tomrochette.com`, backed by a D1 database.
D1 is Cloudflare's SQLite-based database service ([Cloudflare D1](https://developers.cloudflare.com/d1/)).
The Worker runs on the same platform and needs no server process to manage ([Cloudflare Workers](https://developers.cloudflare.com/workers/)).

The browser loads a small script from the article page and calls the Worker over HTTP.

```mermaid
flowchart LR
    Reader["Browser on tomrochette.com"] --> Hugo["Hugo page<br/>comments.js"]
    Hugo -->|"GET, POST, DELETE /api/*"| Worker["Cloudflare Worker<br/>comments.tomrochette.com"]
    Worker -->|"SQL"| D1[("D1 database")]
    Worker -->|"OAuth code exchange"| GitHub["GitHub OAuth"]
    Worker -->|"OAuth code exchange"| Google["Google OAuth"]
    Hugo -.->|"X-Visitor-Id header"| Worker
```

The page asks for three things when it loads.
It fetches `/api/auth/me` for the current session and the configured sign-in providers, `/api/reactions` for the article's reaction counts and the reader's own reaction, and `/api/comments` for the article's comments.
The Worker returns JSON, and the Hugo script renders the UI.

The full source lives in the [`comments-worker/` directory](https://github.com/tomzx/blog.tomrochette.com/tree/master/comments-worker).
The client script is vanilla JavaScript with no framework or build step.

## Sign-in with GitHub and Google without storing passwords

The Worker never sees a password.
It runs the OAuth authorization code flow for GitHub or Google ([GitHub OAuth docs](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps), [Google OAuth docs](https://developers.google.com/identity/protocols/oauth2/web-server)).
When a reader clicks GitHub, the Worker redirects to GitHub with a state value and a short-lived `HttpOnly` state cookie that stores the state and the page to return to.
On callback, the Worker checks the state, exchanges the code for an access token on the server, fetches the user profile, and sets a signed session cookie.

The session cookie is `HttpOnly`, `Secure`, `SameSite=Lax`, and valid for 30 days.
Its payload contains the provider user id, display name, avatar URL, and expiry, all signed with an HMAC so the browser cannot change it.

`SameSite=Lax` is the reason the Worker lives at `comments.tomrochette.com` instead of a `workers.dev` hostname.
Cookies are scoped to a site, which is the registrable domain plus scheme, not an origin ([SameSite cookies explained](https://web.dev/articles/samesite-cookies-explained)).
A Worker on `workers.dev` is a different site from `tomrochette.com`, so the browser would not send the session cookie on fetch requests from the blog.
A subdomain under `tomrochette.com` shares the site and keeps the cookie flow simple.

The providers are optional.
`/api/auth/me` returns the providers that have client id and secret values configured, and the page renders only those sign-in buttons.
If I add Google credentials later, the button appears without a frontend deploy.

## Comments stay plain and owned by the reader

Comments are rows in a `comments` table with the article path, the provider user id, the display name, avatar URL, body, and timestamp.
The body is plain text.
The browser renders it with `textContent` and CSS whitespace handling, so a comment cannot inject HTML or script into the page.

Posting a comment requires a valid session.
Deleting a comment checks that the signed-in user owns the row.
There is no administrator UI in the Worker; moderation happens through D1 SQL commands when needed.

The Worker stores the profile fields on each comment instead of joining a users table.
That keeps the worker smaller, at the cost of repeating the display name and avatar on every comment from the same reader.
For a personal blog with low comment volume, the tradeoff is fine.

## Anonymous reactions with one emoji per reader

Reactions are the part that giscus could not provide.
They require no account, and the Worker records one reaction per reader and article.

A signed-in reader is identified by the account id in the session cookie.
Anonymous readers get a fingerprint derived from request data:

- `CF-Connecting-IP`, Cloudflare's client IP header.
- The `User-Agent` header.
- The `Accept-Language` header.
- An `X-Visitor-Id` header generated by the page and stored in `localStorage`.

The Worker hashes those fields with HMAC-SHA256 using its app secret and prefixes the result with `anon:`.
Signed-in identities use the `user:` prefix, and the fingerprint is never returned to the browser.

The `reactions` table stores this value in an `identity` column, with a primary key on `(post_slug, emoji, identity)` and a unique index on `(post_slug, identity)`, which enforces one reaction per reader and article.

Posting a reaction uses an upsert on that unique index.
If the reader already has the same emoji, the write changes nothing and returns `counted: false`.
If the reader picks another emoji, the row updates in place, so the old count drops and the new count rises.
Deleting a reaction removes the row for that identity and article, which is how clicking an active reaction removes it.

**Any single emoji is allowed, but not a string of emoji.**
Validation checks that the value uses emoji code points and that `Intl.Segmenter` with grapheme granularity reports one grapheme cluster.
That accepts a flag, a skin tone modification, a keycap, or a joined family sequence as one emoji.
It rejects `😀😀`, plain words, and digits.
The default buttons return `👍`, `👎`, `❤️`, `😄`, `🎉`, and `🤔` from the Worker, and the picker adds a grid plus a text field for any other single emoji.

For anonymous readers, the fingerprint is a speed bump, not an identity system.
Clearing `localStorage`, switching browsers, or changing networks produces a new fingerprint.
That is acceptable for stopping accidental repeats and casual voting from one browser.
It will not stop a determined person from voting more than once.

## When a backend is worth owning

giscus is still the simpler choice for a blog that only needs GitHub Discussions comments and GitHub reactions.
It needs no database, no OAuth app setup, and no Worker deployment.
GitHub handles the identity, storage, and moderation UI.

The calculation changes when the site needs features the GitHub model does not expose.
Anonymous reactions, arbitrary emoji, a second sign-in provider, and a one-reaction-per-reader rule all required code outside GitHub Discussions.
A Cloudflare Worker with D1 is small enough to own: one Worker file, two SQL migrations, a static partial, and a test suite that runs in Node.
There is no server to patch and no user password table to protect.

Ownership has limits to accept up front.
The fingerprint can be reset by the reader, the session cookie is stateless so logout clears the browser cookie without revoking a copied token, and comment moderation uses SQL instead of a dashboard.
Those are reasonable tradeoffs for a personal blog, and they would need more work for a product with a trust requirement.

The result fits the way I want this site to work.
The page stays static, the backend stays small, and the reader can leave a sentence or a single emoji without creating a GitHub account.

## References

- [giscus](https://github.com/giscus/giscus) - GitHub Discussions comment widget that the Worker replaces.
- [giscus issue #65: Support anonymous comments](https://github.com/giscus/giscus/issues/65) - open request showing the GitHub account requirement.
- [giscus issue #1196: Config option to limit reactions](https://github.com/giscus/giscus/issues/1196) - open request for reaction policy control.
- [giscus issue #862: Suggestion to allow only showing post reactions](https://github.com/giscus/giscus/issues/862) - open request around reaction display.
- [GitHub GraphQL reference: ReactionContent](https://docs.github.com/en/graphql/reference/enums#reactioncontent) - the fixed reaction values available through GitHub's API.
- [GitHub Docs: Authorizing OAuth apps](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps) - GitHub authorization code flow and token exchange.
- [Google Identity: Using OAuth 2.0 for Web Server Applications](https://developers.google.com/identity/protocols/oauth2/web-server) - Google authorization code flow and user info.
- [Cloudflare Workers documentation](https://developers.cloudflare.com/workers/) - the Worker runtime and deployment model.
- [Cloudflare D1 documentation](https://developers.cloudflare.com/d1/) - SQLite database service used for comments and reactions.
- [web.dev: SameSite cookies explained](https://web.dev/articles/samesite-cookies-explained) - site versus origin cookie scope and `SameSite=Lax`.
- [RFC 6749: The OAuth 2.0 Authorization Framework](https://www.rfc-editor.org/rfc/rfc6749) - the authorization code grant used by both providers.
- [Comments worker source](https://github.com/tomzx/blog.tomrochette.com/tree/master/comments-worker) - Worker code, migrations, tests, and setup notes.
