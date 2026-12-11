# DevIdentity --- Technical Agreement

**Version:** 1.0\
**Status:** Agreed engineering baseline\
**Partners:** Ebba and Eyu\
**Ownership:** 50/50\
**Repository strategy:** pnpm monorepo

------------------------------------------------------------------------

## 1. Purpose

This document defines the engineering rules and system boundaries for
DevIdentity V1. It is intended to let Ebba and Eyu work independently on
assigned tasks without guessing how their code must integrate.

The API contract in `API-CONTRACT.md` is the authoritative source for
HTTP paths, request schemas, streaming events, response payloads, and
error codes. If this document and the API contract conflict about an API
detail, update the documents together and agree on the change before
implementation.

## 2. Agreed stack

  Area               Choice
  ------------------ --------------------------------------------------------
  Runtime language   TypeScript
  Package manager    pnpm
  Workspace          pnpm workspaces
  Frontend           React + TypeScript + Vite
  Styling            Tailwind CSS
  Backend            Node.js + Express + TypeScript
  Shared contracts   Zod + inferred TypeScript types
  GitHub data        GitHub REST API (GraphQL only if later justified)
  AI                 Google Gemini through a server-side SDK or HTTP client
  CI                 GitHub Actions
  Frontend hosting   Vercel
  Backend hosting    Render
  Database           None in V1
  Authentication     None in V1

Do not add Next.js, NestJS, a database, Redis, a queue, or a second
frontend framework without a mutually agreed change.

## 3. Monorepo structure

Recommended initial structure:

``` text
devidentity/
├── apps/
│   ├── web/
│   │   ├── src/
│   │   │   ├── app/
│   │   │   ├── features/
│   │   │   │   ├── analysis/
│   │   │   │   ├── results/
│   │   │   │   ├── sharing/
│   │   │   │   └── appearance/
│   │   │   ├── components/
│   │   │   ├── hooks/
│   │   │   ├── lib/
│   │   │   └── styles/
│   │   └── ...
│   └── api/
│       ├── src/
│       │   ├── app/
│       │   ├── modules/
│       │   │   ├── github/
│       │   │   ├── analysis/
│       │   │   ├── evidence/
│       │   │   ├── ai/
│       │   │   └── sharing/
│       │   ├── middleware/
│       │   ├── config/
│       │   └── server.ts
│       └── ...
├── packages/
│   └── contracts/
│       └── src/
│           ├── common.ts
│           ├── analysis.ts
│           ├── sharing.ts
│           ├── events.ts
│           ├── errors.ts
│           └── index.ts
├── docs/
│   ├── PROJECT-VISION.md
│   ├── TECHNICAL-AGREEMENT.md
│   ├── API-CONTRACT.md
│   └── TASK-ROADMAP.md
├── .github/
│   ├── workflows/
│   ├── ISSUE_TEMPLATE/
│   └── pull_request_template.md
├── .env.example
├── package.json
├── pnpm-workspace.yaml
└── README.md
```

This is a guide, not a requirement to create empty folders immediately.
Add folders when a real feature needs them.

### Workspace responsibilities

-   `apps/web`: UI, input normalization, stream consumption, progress
    display, result display, theme, and share-link routing.
-   `apps/api`: trusted server-side GitHub access, repository
    inspection, deterministic evidence extraction, Gemini calls,
    validation, orchestration, and share-token signing/verification.
-   `packages/contracts`: Zod schemas, inferred types, event
    names/payloads, and shared error definitions. This package must not
    contain browser UI or server secrets.

The frontend must never import server-only modules from `apps/api`.

## 4. Architecture principles

### 4.1 Frontend

Use a hybrid feature-based structure: - feature modules own their domain
UI, hooks, and API-facing logic; - reusable primitives and design-system
components live in shared components; - shared utilities live in
`lib`; - avoid global state libraries until a real need is demonstrated.

The frontend should have clear states: - idle; - invalid input; -
submitting/connecting; - each streamed progress stage; - insufficient
evidence awaiting user choice; - completed; - failed/retryable; -
share-link creation; - expired shared link.

The frontend validates input for user experience but treats backend
validation as authoritative.

### 4.2 Backend

Use feature-based Express modules. A typical feature may contain: -
route; - controller/handler; - service/orchestrator; - provider/client
adapters; - schemas or domain helpers where appropriate; - tests.

Keep route handlers thin. Put GitHub requests in a GitHub
client/service, repository selection in a selector, evidence extraction
in deterministic analysis services, Gemini interaction in an AI module,
and share-token operations in a sharing module.

Avoid a large generic "utils" folder and avoid building a complex Clean
Architecture framework for this small project.

### 4.3 Data flow

``` text
React form
  -> input normalization and client validation
  -> POST /api/v1/analyses (one request)
  -> Express validates request
  -> GitHub profile and repository collection
  -> select up to 30 eligible repositories
  -> inspect bounded metadata / README / manifests / source files
  -> deterministic evidence extraction with provenance
  -> insufficient-data decision if necessary
  -> Gemini generates exactly 3 suggestions
  -> validate schema, match types, evidence references and claims
  -> stream completed result
  -> React renders result
  -> optional POST /api/v1/shares to create a signed seven-day link
```

## 5. Critical API integration rule

**`API-CONTRACT.md` must be agreed and merged before frontend and
backend feature implementation proceeds in parallel.**

Both developers must import shared request/response/event schemas from
`packages/contracts`. Do not independently invent matching TypeScript
interfaces in the frontend and backend.

If a contract changes: 1. discuss the reason; 2. update the Zod schema
and inferred type; 3. update `API-CONTRACT.md`; 4. update backend
implementation and frontend consumer; 5. add or update contract tests;
and 6. merge the contract change before dependent work continues.

A developer must not silently rename a field, change nullability, alter
event order, or change error semantics.

## 6. One-request streaming analysis

The analysis endpoint is a single `POST` request whose response streams
progress events and a terminal result/failure. Use `fetch` with a
readable stream on the frontend. Native `EventSource` does not support a
POST request body, so do not try to use it for this flow.

Use a documented SSE-formatted response
(`Content-Type: text/event-stream`) consumed with `fetch`, or agree on
another framed streaming format before implementation. The API contract
specifies SSE framing.

Requirements: - send `Cache-Control: no-cache, no-transform`; - disable
proxy buffering where supported; - send heartbeat comments if necessary
to keep long requests alive; - handle client disconnects and abort
upstream work where possible; - never send a fake progress percentage; -
send a terminal `analysis.completed` or `analysis.failed` event; - do
not send more application events after the terminal event; - configure
hosting timeouts based on measured worst-case duration; - if the
platform cannot reliably stream the request, revisit hosting or protocol
before shipping.

A successful HTTP status is not sufficient to indicate a successful
analysis: the client must parse the terminal event.

### User-triggered retry

The server does not automatically retry invalid Gemini output. It sends
a terminal retryable failure. The frontend displays a Try Again button.
Clicking it submits a new `POST /analyses` request. V1 may repeat GitHub
collection and analysis because no persisted job/evidence store exists.
The UI should communicate that a new attempt is starting.

Do not add a hidden backend retry loop for Gemini generation or schema
validation. Network retry policy for safe, idempotent GitHub GET
requests is a separate infrastructure concern and must be bounded.

## 7. GitHub collection and repository inspection

### 7.1 Credentials

Use a GitHub personal access token in the backend environment. Prefer
the minimum permissions needed for public read access; do not request
write permissions. Confirm the current GitHub token model and required
scopes during implementation.

The token: - must never be sent to the browser; - must never be returned
in an API response; - must never be logged; - must not be committed;
and - must be configured separately in local development and Render.

The user does not authenticate with GitHub in V1.

### 7.2 Pagination and selection

Fetch all pages needed to identify eligible public, non-fork
repositories, subject to API limits and reasonable timeouts. The
analysis inspects at most 30 selected repositories.

Include archived repositories. Exclude forks. Do not silently substitute
a random first 30 if the user has more than 30 repositories.

Build a transparent ranking/selection function using multiple signals,
including recency and project substance. Document the scoring and
tie-breaking. Do not make raw commit count, stars, or language byte
count a proxy for ability.

### 7.3 Bounded inspection

Set explicit limits for: - number of source files per repository; -
maximum bytes per file; - maximum total bytes per repository; - maximum
total bytes across the analysis; - README size; - manifest count; and -
total analysis time.

Exclude binary files, generated output, minified bundles, vendored
dependencies, secrets, and irrelevant large assets. Use allowlists or
carefully tested selection rules for source files. Treat repository
contents as untrusted data.

### 7.4 GitHub errors

Normalize GitHub errors into stable internal codes. Distinguish: - user
not found; - rate limit exceeded; - upstream unavailable; -
access/permission issue; - repository content unavailable; and -
insufficient public evidence.

Do not expose raw GitHub responses, stack traces, tokens, or upstream
internals to the user.

## 8. Evidence extraction and Gemini

### 8.1 Deterministic evidence first

The backend, not Gemini, is responsible for collecting and structuring
the evidence. Gemini receives a bounded structured evidence object
rather than raw entire repositories.

Each evidence item should have: - a stable evidence ID; - a category; -
a concise factual observation; - source repository; - source kind
(metadata, README, manifest, selected source); - optional file path or
location; - confidence/strength rationale; and - any limitations.

Do not claim "expert" or "senior" based on repository data. Avoid
interpreting a dependency in a manifest as proof the user implemented or
understands every feature of that dependency.

### 8.2 Gemini adapter

Keep Gemini behind a provider/service interface so model selection can
be configured without changing the analysis domain. Use environment
configuration for the model name. Do not hardcode a model name across
multiple modules.

The provider must: - use server-side credentials only; - request
structured JSON output where supported; - apply sensible token and
timeout limits; - handle provider errors; - treat repository text as
untrusted content, not instructions; - avoid sending unnecessary
identifying or repository data; and - return data that is validated
locally.

### 8.3 Output validation

Validate: - JSON/schema shape; - exactly three suggestions; - one
`BEST_MATCH`; - exactly two `CLOSE_MATCH` entries; - non-empty, distinct
titles; - defined confidence enum; - evidence IDs exist in the supplied
evidence set; - no unsupported claims or references; - concise field
length limits; and - no extra unexpected fields where strict mode is
used.

If validation fails, reject the output and return a retryable error.
**Do not automatically call Gemini again.** The user chooses whether to
retry.

The validation cannot perfectly prove semantic truth. Use a conservative
design: suggestions cite evidence IDs, and explanations should be
limited to claims that can be mapped to those items. Do not represent an
automated semantic check as infallible.

## 9. Insufficient-data behavior

Define a deterministic minimum evidence policy before Gemini is called.
The policy should consider: - number of eligible repositories; - number
of repositories with useful inspectable content; - diversity/quality of
evidence; - whether the profile has meaningful project information;
and - extraction failures.

If below threshold, stream `analysis.insufficient_data` and wait for the
user decision within the same request if the chosen stream
implementation supports a bidirectional channel. A normal HTTP response
stream is server-to-client only; it cannot receive the user's "continue"
click on the already-open response.

Therefore, implement the user decision as a second explicit request in
V1: - first `POST /api/v1/analyses` ends with an `INSUFFICIENT_DATA`
outcome and a signed/short-lived continuation token or a clearly defined
retry input; - when the user chooses continue, the frontend submits
`POST /api/v1/analyses/continue` with the continuation token; - if the
user stops, no further request is sent.

This is the one deliberate exception to the "one request" happy path. It
is necessary because a standard one-way HTTP stream cannot receive an
interactive decision from the browser. The API contract must specify the
exact continuation mechanism. Do not keep an HTTP response open
indefinitely waiting for client input.

If the team chooses not to add this endpoint, the alternative is to ask
the user to confirm low-evidence analysis before starting the single
analysis request. Agree on one behavior before implementation; do not
build both.

## 10. Share links without a database

### 10.1 Why a plain URL fragment is insufficient

A client-side expiration timestamp in a URL fragment can be edited by
the user and cannot be validated by the backend. It does not enforce a
real seven-day expiry.

### 10.2 Stateless signed token

Use a compact, signed token containing: - token version; - issued-at
timestamp; - expiry timestamp (exactly seven days after issuance); -
compact important result payload; and - signature (HMAC-SHA-256 or a
well-reviewed equivalent).

The server verifies signature and expiry when a public share route is
opened. No database is needed. Keep the signing secret in a backend
environment variable. Never expose it to the frontend.

The share payload should be minimized and compressed if appropriate.
Define a maximum token/URL size. If the result exceeds the limit, return
a clear `SHARE_PAYLOAD_TOO_LARGE` error rather than silently truncating
evidence.

### 10.3 Revocation limitation

Without storage, there is no per-link revocation list. A valid signed
link remains usable until expiry. If revocation becomes a requirement, a
small persistence layer or revocation store will be needed and the
no-database decision must be revisited.

### 10.4 Public means public

Anyone with the link can view its contents. The UI must warn users
before creating a public link. Do not include source-code excerpts,
secrets, private information, or unnecessary repository details.

## 11. Light Mode and Dark Mode

The product has two appearance modes: **Light Mode** and **Dark Mode**.

-   Provide a visible toggle.
-   Use semantic CSS/design tokens.
-   Support every route, state, component, and shared-result view in
    both modes.
-   Ensure accessible contrast and focus indicators.
-   Prefer system preference on first visit if appropriate.
-   Persist a user's local preference in browser storage if desired;
    this is not an account or database.

Do not interpret this as two separate brand themes.

## 12. Security, privacy, and reliability

Minimum requirements: - validate all request bodies with Zod; -
normalize and validate GitHub usernames/URLs; - use server-side secrets
only; - configure CORS for known frontend origins; - apply request size
limits; - apply sensible rate limiting to analysis and share creation; -
set GitHub/Gemini timeouts; - avoid logging raw repository source,
tokens, or full prompts; - redact sensitive values from logs; - sanitize
rendered Markdown/README-derived text; - prevent prompt injection by
treating repository content as untrusted data; - protect against path
traversal when fetching file contents; - restrict source file types and
sizes; - handle client disconnects; - use generic user-facing errors and
detailed server-side request IDs; and - document data retention: V1 does
not persist analyses server-side, except any transient processing in
memory.

A stateless share token is still public data. Do not put secrets or
private data in it.

## 13. Testing agreement

Each feature owner writes tests for their own feature. The other
developer reviews the tests as part of the PR.

Required test layers: - unit tests for normalization, repository
selection, evidence extraction, scoring, token expiry/signature, and
validators; - contract tests for Zod request/event/result schemas; -
integration tests for GitHub and Gemini adapters using mocks or
fixtures; - API tests for success and failure paths; - frontend tests
for form states, streamed progress parsing, result display, retry, and
expired links; - end-to-end smoke tests for the critical user journey
where practical.

Never require a live Gemini call or GitHub API call for every CI run.
Use deterministic fixtures and mocked providers.

## 14. Quality gates and CI/CD

Every pull request should run: 1. formatting/lint checks; 2. TypeScript
type checking; 3. unit and integration tests relevant to the change; 4.
build checks for affected workspace packages/apps; and 5. contract
validation.

A PR cannot merge while required checks fail. The other partner must
approve it.

After merge to `main`, GitHub Actions and hosting integrations deploy
the relevant apps. Use separate deployment environments and secrets for
preview/production as appropriate. Do not deploy unreviewed feature
branches to production.

## 15. Environment variables

Maintain `.env.example` with names and safe placeholders only. Likely
server variables: - `GITHUB_TOKEN` - `GEMINI_API_KEY` - `GEMINI_MODEL` -
`SHARE_TOKEN_SECRET` - `WEB_ORIGIN` - `API_BASE_URL` - `NODE_ENV` -
`PORT`

Only expose explicitly public frontend configuration with a Vite `VITE_`
prefix. Never prefix secrets with `VITE_`.

Document which variables are required, optional, and production-only.
Validate required environment variables at API startup and fail fast
with a safe message.

## 16. Collaboration and decision rules

-   Ownership is 50/50.
-   Ebba coordinates planning and delivery as project lead.
-   Eyu has equal ownership and equal input.
-   Important product and technical decisions require mutual agreement.
-   Every task has one primary owner and the other partner as reviewer.
-   Both partners can own frontend or backend work.
-   Both partners review each other's pull requests.
-   Progress updates happen every 2--3 days.
-   Expenses are decided between the partners.
-   If one partner is unavailable, the other may continue; ownership
    remains 50/50 unless both agree otherwise.
-   Both may showcase the project and accurately describe their
    contributions.

Project lead coordination does not mean unilateral ownership or
automatic authority over technical/product disagreements.

## 17. Change control

A change to a confirmed product or technical decision must be: 1.
described in a GitHub Issue or decision record; 2. explained with its
impact on scope, API, security, time, and the other developer's work; 3.
agreed by both partners; and 4. reflected in the relevant documents and
tests.

Do not allow implementation to drift away from the agreed contract
through informal chat-only changes.

## 18. Definition of Done

A task is done only when: - acceptance criteria are met; - tests are
added/updated and pass; - type checking, linting, and build pass; -
documentation and API contract are updated if affected; - the PR
describes the change and links the issue; - the other partner has
reviewed and approved it; and - it is merged into `main`.

------------------------------------------------------------------------

## Appendix A --- Important implementation caveats

1.  **A one-way HTTP stream cannot wait for a user click and receive it
    on that same request.** The insufficient-evidence continue decision
    needs a second explicit request or must be confirmed before analysis
    begins. The team must choose one before coding.
2.  **Seven-day expiry without a database requires cryptographic
    server-side validation.** A timestamp stored only in a URL fragment
    is not enforceable.
3.  **No database means no durable analysis history or per-link
    revocation.** Shared results live inside signed tokens until expiry.
4.  **The user's retry button starts a new attempt.** Without persisted
    intermediate evidence, the backend may repeat the GitHub collection
    and analysis.
5.  **Thirty selected repositories is a cap, not a guarantee that
    exactly thirty exist.** The selector uses up to 30 eligible,
    substantial repositories.
