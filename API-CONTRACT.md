# DevIdentity --- API Contract

**Version:** 1.0\
**Base path:** `/api/v1`\
**Status:** Proposed implementation contract for mutual approval\
**Consumers:** `apps/web` and `apps/api`\
**Shared source of truth:** `packages/contracts`

> This document is intentionally explicit. The frontend and backend must
> implement the same contract. Do not create separate, hand-maintained
> request or response interfaces.

------------------------------------------------------------------------

## 1. API conventions

-   Base URL is environment-specific.
-   All JSON request bodies use `Content-Type: application/json`.
-   All non-streaming JSON responses use UTF-8 JSON.
-   All timestamps are ISO 8601 UTC strings.
-   API paths are versioned under `/api/v1`.
-   Request validation is performed by the backend using shared Zod
    schemas.
-   The frontend may validate earlier for usability, but backend
    validation is authoritative.
-   Every request should have a server-generated `requestId` for
    diagnostics.
-   Never expose stack traces, provider secrets, raw upstream responses,
    or internal prompts.

### Base endpoints

  -----------------------------------------------------------------------
  Method                  Path                    Purpose
  ----------------------- ----------------------- -----------------------
  GET                     `/health`               Health/readiness
                                                  response

  POST                    `/analyses`             Submit one analysis and
                                                  stream progress +
                                                  terminal outcome

  POST                    `/analyses/continue`    Continue after
                                                  insufficient-data
                                                  confirmation, if
                                                  interactive
                                                  continuation is
                                                  retained

  POST                    `/shares`               Create a signed
                                                  seven-day public share
                                                  link

  GET                     `/shares/:token`        Verify and resolve a
                                                  public share token
  -----------------------------------------------------------------------

The `/analyses/continue` endpoint is required only if the team keeps the
decision to let users choose whether to proceed after the backend
discovers insufficient evidence. See Section 7.

## 2. Input normalization

The UI accepts a GitHub username or profile URL. It should normalize
these forms: - `octocat` - `https://github.com/octocat` -
`https://www.github.com/octocat/`

Reject URLs that are not GitHub profile URLs, including repository URLs
such as `/owner/repo`, arbitrary domains, query/fragment tricks,
credentials in URLs, or extra path segments.

The backend repeats normalization and validation. The API request should
send the normalized username, not the original arbitrary URL.

### `POST /analyses` request

``` json
{
  "username": "octocat",
  "allowLimitedEvidence": false
}
```

`continueWithLimitedEvidence` is only used if the product chooses
pre-confirmation before analysis. If the chosen flow uses a continuation
endpoint, omit this property from the initial request and use the
continuation token described in Section 7. Do not support both flows
simultaneously without a documented reason.

### Zod contract sketch

``` ts
import { z } from "zod";

export const GitHubUsernameSchema = z
  .string()
  .trim()
  .min(1)
  .max(39)
  .regex(/^[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?$/);

export const CreateAnalysisRequestSchema = z.object({
  username: GitHubUsernameSchema,
  allowLimitedEvidence: z.boolean().default(false),
}).strict();

export type CreateAnalysisRequest =
  z.infer<typeof CreateAnalysisRequestSchema>;
```

GitHub's exact username constraints should be checked against current
GitHub documentation during implementation. The schema is a first
validation layer, not a replacement for the GitHub lookup.

## 3. Streaming response

### Why `fetch` streaming

The user expects one submit action and visible progress. The frontend
sends one POST and consumes the response stream.

Native browser `EventSource` does not support a POST body. Therefore: -
use `fetch()` with a `ReadableStream` response reader; - frame events
using Server-Sent Events (SSE) syntax; and - parse events incrementally,
including events split across network chunks.

### Response headers

``` http
HTTP/1.1 200 OK
Content-Type: text/event-stream; charset=utf-8
Cache-Control: no-cache, no-transform
Connection: keep-alive
X-Accel-Buffering: no
```

`X-Accel-Buffering` is useful for compatible proxies; hosting behavior
must be verified. Do not assume every platform honors it.

### Event framing

Each event follows standard SSE framing:

``` text
event: analysis.progress
data: {"requestId":"req_...","stage":"collecting_repositories","message":"Collecting public repositories..."}
```

Events end with a blank line. JSON is encoded on one `data:` line for
V1. The frontend parser must support partial chunks and multiple events
in a single chunk.

### Event sequence

A normal successful sequence:

1.  `analysis.started`
2.  zero or more `analysis.progress`
3.  optional `analysis.insufficient_data` only if the chosen flow uses
    an explicit user decision
4.  `analysis.completed` OR `analysis.failed`

No application events are sent after a terminal event.

### 3.1 `analysis.started`

``` json
{
  "requestId": "req_01J...",
  "username": "octocat",
  "startedAt": "2026-11-18T18:00:00.000Z"
}
```

### 3.2 `analysis.progress`

``` json
{
  "requestId": "req_01J...",
  "stage": "inspecting_repositories",
  "message": "Inspecting selected project files...",
  "completed": 8,
  "total": 20
}
```

Allowed stages: - `validating_profile` - `collecting_repositories` -
`selecting_repositories` - `inspecting_repositories` -
`extracting_evidence` - `checking_evidence` - `generating_identities` -
`validating_identities` - `preparing_result`

`completed` and `total` are optional. Include them only when the backend
knows truthful values. Never invent a percentage. `message` is
user-facing and must not reveal internal errors or secrets.

### 3.3 `analysis.completed`

``` json
{
  "requestId": "req_01J...",
  "result": {
    "analysisId": "an_01J...",
    "username": "octocat",
    "profile": {
      "displayName": "The Octocat",
      "avatarUrl": "https://avatars.githubusercontent.com/u/583231?v=4",
      "profileUrl": "https://github.com/octocat"
    },
    "generatedAt": "2026-11-18T18:05:00.000Z",
    "limitedEvidence": false,
    "summary": {
      "repositoriesDiscovered": 42,
      "repositoriesEligible": 35,
      "repositoriesAnalyzed": 30,
      "repositoriesExcluded": {
        "forks": 7,
        "selectionLimit": 5
      },
      "languages": [
        { "name": "TypeScript", "evidenceCount": 8 },
        { "name": "JavaScript", "evidenceCount": 6 }
      ],
      "technologyHighlights": ["React", "Node.js", "PostgreSQL"],
      "projectPatterns": ["web applications", "API services"]
    },
    "suggestions": [
      {
        "id": "identity_1",
        "matchType": "BEST_MATCH",
        "title": "Product-Minded Full-Stack Developer",
        "explanation": "Your selected projects show recurring evidence of building user-facing applications and their supporting backend services.",
        "confidence": "MEDIUM",
        "evidence": [
          {
            "evidenceId": "ev_01",
            "summary": "A selected repository contains a React application and a Node.js API.",
            "repository": "octocat/example-app",
            "sourceKind": "manifest"
          }
        ]
      },
      {
        "id": "identity_2",
        "matchType": "CLOSE_MATCH",
        "title": "Backend Application Developer",
        "explanation": "Several projects show API and data-layer implementation patterns.",
        "confidence": "MEDIUM",
        "evidence": [
          {
            "evidenceId": "ev_02",
            "summary": "A selected repository contains API routes and database integration.",
            "repository": "octocat/example-api",
            "sourceKind": "source"
          }
        ]
      },
      {
        "id": "identity_3",
        "matchType": "CLOSE_MATCH",
        "title": "Frontend Application Developer",
        "explanation": "Your projects also show recurring user-interface implementation.",
        "confidence": "LOW",
        "evidence": [
          {
            "evidenceId": "ev_03",
            "summary": "A selected repository contains a component-based frontend application.",
            "repository": "octocat/example-ui",
            "sourceKind": "source"
          }
        ]
      }
    ],
    "methodology": {
      "version": "1.0",
      "summary": "Titles are generated from structured evidence collected from selected public repositories.",
      "limitations": [
        "Public GitHub activity may not represent all of your work.",
        "Repository evidence does not prove professional mastery."
      ]
    }
  }
}
```

The values above are illustrative only. Do not hardcode them.

### Result schema requirements

-   `suggestions` must contain exactly three entries.
-   Exactly one entry must have `matchType: "BEST_MATCH"`.
-   Exactly two entries must have `matchType: "CLOSE_MATCH"`.
-   Titles must be non-empty and distinct.
-   Confidence must be `HIGH`, `MEDIUM`, or `LOW`.
-   Evidence references must resolve to evidence collected for the same
    analysis.
-   Summary counts must be internally consistent.
-   URLs must be validated before returning/rendering.
-   Keep shared-result content compact and privacy-conscious.

The full private in-memory analysis may contain more evidence than the
share view. Do not expose raw source files.

### 3.4 `analysis.insufficient_data`

This is a terminal, non-success outcome. It is not an automatic failure
and does not invoke Gemini.

``` json
{
  "requestId": "req_01J...",
  "username": "octocat",
  "code": "INSUFFICIENT_DATA",
  "message": "We found limited public project information. You can continue, but your result may be less reliable.",
  "allowLimitedEvidence": true,
  "summary": {
    "repositoriesDiscovered": 2,
    "repositoriesEligible": 2,
    "repositoriesAnalyzed": 2
  }
}
```

The frontend shows **Continue anyway** and **Go back**. If the user
chooses Continue anyway, submit a new `POST /api/v1/analyses` request
with the same normalized username and `allowLimitedEvidence: true`. The
backend reruns collection and inspection, then continues to Gemini
despite the low-evidence threshold. The resulting analysis must include
a `limitedEvidence: true` flag and visibly low confidence/limitations.
If the user chooses Go back, no request is made.

`allowLimitedEvidence` defaults to `false`. It is a user decision, not a
way to bypass GitHub validation or other safety checks.

### 3.5 `analysis.failed`

A terminal failure uses an event payload such as:

``` json
{
  "requestId": "req_01J...",
  "error": {
    "code": "AI_OUTPUT_INVALID",
    "message": "We couldn't verify the generated suggestions. Please try again.",
    "retryable": true,
    "details": null
  }
}
```

The frontend shows the message and, if `retryable` is true, a **Try
Again** button. Clicking the button submits a new analysis request. The
server does not automatically retry Gemini.

## 4. Error format

For non-streaming JSON endpoints, use:

``` json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Please check the submitted information.",
    "requestId": "req_01J...",
    "details": [
      {
        "field": "username",
        "issue": "Enter a valid GitHub username or profile URL."
      }
    ]
  }
}
```

For streamed analysis failures, use the same error fields inside
`analysis.failed`, with `requestId` at the event level. `details` is
optional and must be safe for the client.

### Error code catalogue

  ------------------------------------------------------------------------------------
  Code                             Suggested HTTP   Meaning           Retryable
                                   status / stream                    
                                   use                                
  -------------------------------- ---------------- ----------------- ----------------
  `VALIDATION_ERROR`               400              Invalid request   No, correct
                                                    or username       input
                                                    format            

  `GITHUB_USER_NOT_FOUND`          404              GitHub profile    No
                                                    does not exist    

  `GITHUB_RATE_LIMITED`            429              GitHub API rate   Yes, later
                                                    limit reached     

  `GITHUB_UNAVAILABLE`             502/503          GitHub could not  Yes
                                                    be reached        

  `GITHUB_ACCESS_ERROR`            502              Required public   Maybe
                                                    data could not be 
                                                    accessed          

  `INSUFFICIENT_DATA`              terminal outcome Not enough        User choice
                                   / 422            evidence for a    
                                                    reliable result   

  `REPOSITORY_INSPECTION_FAILED`   502              Inspection could  Maybe
                                                    not complete      
                                                    sufficiently      

  `AI_PROVIDER_UNAVAILABLE`        terminal failure Gemini            Yes,
                                   / 502            unavailable or    user-triggered
                                                    timed out         

  `AI_OUTPUT_INVALID`              terminal failure Gemini output     Yes,
                                   / 502            failed            user-triggered
                                                    schema/evidence   
                                                    validation        

  `ANALYSIS_TIMEOUT`               504              Analysis exceeded Yes
                                                    allowed duration  

  `SHARE_TOKEN_INVALID`            404              Share token       No
                                                    malformed or      
                                                    signature invalid 

  `SHARE_LINK_EXPIRED`             410              Share link passed No
                                                    expiry            

  `SHARE_PAYLOAD_TOO_LARGE`        413              Compact result    No
                                                    exceeds allowed   
                                                    token size        

  `RATE_LIMITED`                   429              Application rate  Yes, later
                                                    limit reached     

  `INTERNAL_ERROR`                 500              Unexpected server Maybe
                                                    error             
  ------------------------------------------------------------------------------------

Do not expose provider error text directly. The backend logs diagnostic
context with the request ID.

## 5. Insufficient-data decision: required protocol choice

A one-way HTTP response stream cannot receive a user click while it is
streaming. Therefore the product's "let the user decide whether to
continue" requirement cannot be implemented by leaving the same POST
response open and waiting for input.

Choose one of these before implementation:

### Option A --- Pre-confirmation (simplest, preserves one analysis request)

The backend performs a lightweight profile/repository preflight before
the full analysis. If the profile appears sparse, the frontend displays
a warning before the user submits the full analysis request. This may be
approximate because complete evidence inspection has not yet happened.

### Option B --- Explicit continuation endpoint (more accurate)

The first `POST /analyses` performs analysis and ends with an
`INSUFFICIENT_DATA` outcome plus a short-lived, signed continuation
token. The user chooses Continue or Stop. Continue submits:

`POST /api/v1/analyses/continue`

``` json
{
  "continuationToken": "opaque-signed-token",
  "continueWithLimitedEvidence": true
}
```

With no database, the continuation token must contain the minimal
bounded evidence needed to continue, be signed, short-lived,
size-limited, and treated as untrusted until verified. This is more
complex and may create a large token.

**Recommendation:** choose Option A for V1 if keeping a simple
one-request experience is more important. Choose Option B if the user
must make the decision only after full evidence extraction. Record the
choice in both documents before coding.

## 6. Share API

### 6.1 Create share

`POST /api/v1/shares`

Request:

``` json
{
  "result": {
    "...": "compact share-safe result fields"
  }
}
```

The frontend sends only the share-safe result projection. The backend
validates it against `ShareResultSchema`, enforces size limits, creates
an expiry timestamp seven days from issuance, signs the token, and
returns:

``` json
{
  "data": {
    "shareUrl": "https://devidentity.example/share/<token>",
    "expiresAt": "2026-11-25T18:05:00.000Z"
  }
}
```

Do not trust arbitrary frontend result content blindly. Validate shape,
field lengths, URLs, number of suggestions, match types, evidence size,
and allowed properties. The backend signs only a valid compact
projection.

### 6.2 Resolve share

`GET /api/v1/shares/:token`

Success:

``` json
{
  "data": {
    "result": {
      "...": "validated compact share-safe result"
    },
    "issuedAt": "2026-11-18T18:05:00.000Z",
    "expiresAt": "2026-11-25T18:05:00.000Z"
  }
}
```

Expired token:

``` json
{
  "error": {
    "code": "SHARE_LINK_EXPIRED",
    "message": "This shared result link has expired.",
    "requestId": "req_01J..."
  }
}
```

Use HTTP 410 for expired links. Use a generic invalid-link response for
invalid signatures to avoid revealing token internals.

### 6.3 Token requirements

A token must be: - versioned; - signed with a strong server-side
secret; - issued with `iat` and `exp`; - rejected if expired; -
size-limited; - validated before use; and - restricted to share-safe
fields.

A token URL is public. Anyone with it can view the result. Do not put
API keys, source code, private data, or sensitive user data in it.

No database means no per-link revocation. If revocation is required, the
architecture must change.

## 7. Health endpoint

`GET /api/v1/health`

Example:

``` json
{
  "data": {
    "status": "ok",
    "service": "devidentity-api",
    "timestamp": "2026-11-18T18:05:00.000Z"
  }
}
```

Do not expose secrets or detailed infrastructure configuration. A
separate readiness check may verify required configuration without
printing values.

## 8. Shared contracts package

Suggested exports:

``` ts
// packages/contracts/src/index.ts
export * from "./common";
export * from "./analysis";
export * from "./events";
export * from "./errors";
export * from "./sharing";
```

Suggested schema/type names: - `GitHubUsernameSchema` -
`CreateAnalysisRequestSchema` - `AnalysisProgressEventSchema` -
`AnalysisStartedEventSchema` - `AnalysisCompletedEventSchema` -
`AnalysisFailedEventSchema` - `AnalysisSuggestionSchema` -
`AnalysisResultSchema` - `ShareResultSchema` -
`CreateShareRequestSchema` - `CreateShareResponseSchema` -
`ResolveShareResponseSchema` - `ApiErrorSchema`

Both apps import inferred types from this package. Do not duplicate the
interface definitions.

## 9. Frontend expectations

The frontend developer is responsible for: - accepting username or
profile URL; - normalizing accepted input; - showing field-level
validation; - sending exactly the agreed request body; - parsing SSE
incrementally from a POST fetch; - handling events in order; - showing
truthful progress stages; - handling network interruption and
cancellation; - rendering insufficient-data choices according to the
selected protocol; - rendering exactly three suggestions; - displaying
retry only when the server marks a failure retryable; - creating share
links through the share endpoint; - resolving shared links through the
API; - showing expired/invalid link states; and - supporting Light Mode
and Dark Mode.

The frontend must not: - call GitHub directly with the private token; -
call Gemini directly; - invent progress states not supported by the
protocol; - accept a malformed terminal event as success; or - generate
its own share signature.

## 10. Backend expectations

The backend developer is responsible for: - validating and normalizing
usernames; - retrieving GitHub data securely; - selecting up to 30
repositories under the agreed policy; - excluding forks and including
archived repositories; - inspecting bounded metadata, README, manifests,
and selected source files; - extracting structured evidence with
provenance; - determining insufficient evidence; - calling Gemini with
structured evidence; - validating exactly three suggestions and their
evidence; - streaming events in the documented order; - returning
normalized errors; - signing and verifying seven-day share tokens; and -
protecting secrets and upstream services.

The backend must not: - return raw source files or prompts; - expose
credentials; - automatically retry invalid Gemini output; - claim
unsupported analysis certainty; or - persist user analyses in a database
in V1.

## 11. Contract acceptance tests

Before declaring API integration complete, test: 1. valid username
request; 2. valid profile URL normalized by frontend; 3. malformed input
rejected; 4. nonexistent GitHub user; 5. GitHub rate limit; 6. progress
events split across chunks; 7. multiple events arriving in one chunk; 8.
successful terminal result with exactly three suggestions; 9. invalid
Gemini output produces one terminal failure and no automatic second
Gemini call; 10. retry button sends a new request; 11. insufficient-data
flow matches the selected Option A or B; 12. share creation and share
resolution; 13. tampered share token rejected; 14. expired share token
returns 410; 15. oversized share payload rejected; 16. client disconnect
handled without leaking resources; and 17. no secrets appear in
responses or logs.

## 12. Contract change policy

Any change to path, method, request shape, response shape, event name,
event order, field optionality, error code, or retry behavior
requires: - discussion and agreement by Ebba and Eyu; - updating Zod
schemas; - updating this document; - updating frontend and backend
tests; and - a reviewed PR.

The API contract is not "whatever the backend currently returns." It is
an agreed interface both developers build against.
