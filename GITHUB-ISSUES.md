# DevIdentity — GitHub Issues Backlog (T01–T69)

All issues are derived from `PROJECT-VISION.md`, `TECHNICAL-AGREEMENT.md`, `API-CONTRACT.md`, and `TASK-ROADMAP.md`.
Issues are **unassigned** so either partner can claim the next ready issue.

## Dependency & Parallelism Rules
- **Do not bypass dependencies:** An issue with a non-empty `Blocked by` list cannot be started until all listed prerequisite issues are merged into `main`.
- **Work in parallel when unblocked:** Any issues whose prerequisites are already merged (see execution waves below) can be worked on simultaneously by both partners.

## Parallel Execution Waves

- **Wave 0:** `T01`
- **Wave 1:** `T02`, `T04`
- **Wave 2:** `T03`, `T05`
- **Wave 3:** `T06`, `T07`
- **Wave 4:** `T08`, `T10`, `T11`, `T12`, `T13`, `T16`
- **Wave 5:** `T09`, `T14`, `T17`, `T19`, `T33`
- **Wave 6:** `T15`, `T18`, `T20`, `T21`
- **Wave 7:** `T22`
- **Wave 8:** `T23`
- **Wave 9:** `T24`
- **Wave 10:** `T25`
- **Wave 11:** `T26`, `T27`
- **Wave 12:** `T28`, `T29`, `T34`
- **Wave 13:** `T30`, `T35`
- **Wave 14:** `T31`, `T36`
- **Wave 15:** `T32`, `T37`, `T51`
- **Wave 16:** `T38`
- **Wave 17:** `T39`
- **Wave 18:** `T40`
- **Wave 19:** `T41`, `T44`
- **Wave 20:** `T42`
- **Wave 21:** `T43`
- **Wave 22:** `T45`, `T47`
- **Wave 23:** `T46`, `T48`, `T49`, `T50`, `T52`, `T54`
- **Wave 24:** `T53`, `T55`
- **Wave 25:** `T56`, `T57`, `T61`
- **Wave 26:** `T58`
- **Wave 27:** `T59`
- **Wave 28:** `T60`
- **Wave 29:** `T62`
- **Wave 30:** `T63`
- **Wave 31:** `T64`, `T65`
- **Wave 32:** `T66`, `T67`
- **Wave 33:** `T68`
- **Wave 34:** `T69`

---

## Phase 0: Agreement and repository foundation

### [T01] Review and approve product vision

**Labels:** `phase-0`, `docs`, `priority:high`

**Phase:** Phase 0: Agreement and repository foundation  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by:** None — ready to start immediately.
- **Blocks:** `T02`, `T03`, `T04`, `T51`

## Summary
Both partners review `PROJECT-VISION.md` to align on V1 product scope, core promise, user journey, non-goals, and success criteria before any code or repo setup begins.

## Reference Docs
- `PROJECT-VISION.md`
- `README.md`

## Acceptance Criteria
- [ ] Both partners have read `PROJECT-VISION.md` end-to-end.
- [ ] V1 included and excluded scope (Section 9) is mutually agreed.
- [ ] Any scope adjustments are committed/recorded in `PROJECT-VISION.md`.

## Test Expectations
- [ ] Sign-off comment from both partners on the issue.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T02] Review and approve technical agreement

**Labels:** `phase-0`, `docs`, `priority:high`

**Phase:** Phase 0: Agreement and repository foundation  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T01`
- **Blocks:** `T03`

## Summary
Review and approve `TECHNICAL-AGREEMENT.md` covering stack (React/Vite, Express, Zod, pnpm monorepo), security rules, GitHub/Gemini constraints, testing, and PR workflow.

## Reference Docs
- `TECHNICAL-AGREEMENT.md`

## Acceptance Criteria
- [ ] Both partners have read `TECHNICAL-AGREEMENT.md`.
- [ ] Monorepo layout, branch naming, PR review rules, and Definition of Done are agreed.
- [ ] Any technical changes are documented in `TECHNICAL-AGREEMENT.md`.

## Test Expectations
- [ ] Sign-off comment from both partners on the issue.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T03] Review and approve API contract, including insufficient-data protocol choice

**Labels:** `phase-0`, `docs`, `contracts`, `priority:high`

**Phase:** Phase 0: Agreement and repository foundation  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T01`, `T02`
- **Blocks:** `T11`, `T12`, `T13`

## Summary
Review `API-CONTRACT.md` and resolve the required decision in Section 5 (Option A pre-confirmation vs Option B explicit continuation endpoint) for insufficient-data handling.

## Reference Docs
- `API-CONTRACT.md`
- `README.md`

## Acceptance Criteria
- [ ] Both partners agree on `API-CONTRACT.md` endpoints, SSE event schemas, and error codes.
- [ ] Insufficient-data protocol (Option A or Option B in Section 5) is explicitly chosen.
- [ ] `API-CONTRACT.md` and `TECHNICAL-AGREEMENT.md` are updated to reflect the chosen option.

## Test Expectations
- [ ] Sign-off comment from both partners recording the chosen Section 5 option.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T04] Create GitHub repository and protect main

**Labels:** `phase-0`, `infra`, `priority:high`

**Phase:** Phase 0: Agreement and repository foundation  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T01`
- **Blocks:** `T05`

## Summary
Initialize the GitHub repository, push the baseline planning docs, and configure branch protection on `main` so no direct pushes or unreviewed merges are possible.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#16-collaboration-and-decision-rules`
- `TASK-ROADMAP.md#1-how-to-use-this-roadmap`

## Acceptance Criteria
- [ ] GitHub repository exists and both partners have collaborator/admin access.
- [ ] Baseline planning markdown files are committed to `main`.
- [ ] Branch protection on `main` requires Pull Requests with at least 1 peer approval before merge.
- [ ] Direct pushes to `main` are blocked.

## Test Expectations
- [ ] Verify direct push to `main` is rejected and PR approval rule is active.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T05] Initialize pnpm workspace and root scripts

**Labels:** `phase-0`, `infra`, `priority:high`

**Phase:** Phase 0: Agreement and repository foundation  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T04`
- **Blocks:** `T06`, `T07`

## Summary
Set up root `package.json`, `pnpm-workspace.yaml`, `.gitignore`, and root workspace scripts (`dev`, `build`, `lint`, `typecheck`, `test`).

## Reference Docs
- `TECHNICAL-AGREEMENT.md#3-monorepo-structure`

## Acceptance Criteria
- [ ] `pnpm-workspace.yaml` defines `apps/*` and `packages/*`.
- [ ] Root `package.json` includes workspace-wide scripts.
- [ ] `.gitignore` excludes `node_modules`, `dist`, `.env*` (except `.env.example`), and logs.
- [ ] `pnpm install` succeeds cleanly from repository root.

## Test Expectations
- [ ] Run `pnpm install` and verify workspace resolution.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T06] Scaffold React/Vite web app and Express API app

**Labels:** `phase-0`, `frontend`, `backend`, `infra`

**Phase:** Phase 0: Agreement and repository foundation  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T05`
- **Blocks:** `T08`, `T10`, `T16`

## Summary
Create `apps/web` (React + Vite + TypeScript) and `apps/api` (Express + TypeScript) skeleton packages wired into the pnpm workspace.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#2-agreed-stack`
- `TECHNICAL-AGREEMENT.md#3-monorepo-structure`

## Acceptance Criteria
- [ ] `apps/web` builds and starts Vite dev server.
- [ ] `apps/api` builds and starts Express server.
- [ ] Both apps have `dev`, `build`, `typecheck`, and `test` scripts.

## Test Expectations
- [ ] Both `apps/web` and `apps/api` build and start locally without errors.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T07] Create shared packages/contracts package with Zod

**Labels:** `phase-0`, `contracts`, `infra`

**Phase:** Phase 0: Agreement and repository foundation  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T05`
- **Blocks:** `T08`, `T11`, `T12`, `T13`

## Summary
Create `packages/contracts` with Zod and TypeScript configuration so both `apps/web` and `apps/api` import shared schemas and inferred types from one source of truth.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#3-monorepo-structure`
- `API-CONTRACT.md#8-shared-contracts-package`

## Acceptance Criteria
- [ ] `packages/contracts` exports TypeScript types and Zod schemas.
- [ ] Both `apps/web` and `apps/api` depend on `@devidentity/contracts` (workspace protocol).
- [ ] `packages/contracts` builds cleanly and resolves in both apps.

## Test Expectations
- [ ] Build `packages/contracts` and verify import resolution in `apps/web` and `apps/api`.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T08] Configure formatting, linting, TypeScript and test tooling

**Labels:** `phase-0`, `infra`, `testing`

**Phase:** Phase 0: Agreement and repository foundation  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T06`, `T07`
- **Blocks:** `T09`

## Summary
Configure shared ESLint, Prettier, strict `tsconfig.base.json`, and Vitest across root, `apps/web`, `apps/api`, and `packages/contracts`.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#13-testing-agreement`
- `TECHNICAL-AGREEMENT.md#14-quality-gates-and-cicd`

## Acceptance Criteria
- [ ] Root `pnpm lint`, `pnpm format:check`, `pnpm typecheck`, `pnpm test`, and `pnpm build` run across all packages.
- [ ] TypeScript strict mode is enabled.

## Test Expectations
- [ ] Run `pnpm lint && pnpm typecheck && pnpm test && pnpm build` from root and confirm exit code 0.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T09] Add GitHub Actions PR checks

**Labels:** `phase-0`, `infra`, `testing`

**Phase:** Phase 0: Agreement and repository foundation  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T08`
- **Blocks:** `T64`, `T65`

## Summary
Add `.github/workflows/ci.yml` to run formatting/lint, type-check, tests, and build on every pull request and push to `main`, and mark it as a required status check.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#14-quality-gates-and-cicd`

## Acceptance Criteria
- [ ] PR workflow runs `pnpm install`, lint, typecheck, test, and build.
- [ ] CI passes on a test PR without requiring live GitHub/Gemini secrets.
- [ ] Branch protection requires CI checks to pass before merge.

## Test Expectations
- [ ] Open a PR and verify GitHub Actions executes and passes all steps.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T10] Add .env.example, environment validation and README setup guide

**Labels:** `phase-0`, `backend`, `docs`, `security`

**Phase:** Phase 0: Agreement and repository foundation  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T06`
- **Blocks:** `T21`, `T33`

## Summary
Create `.env.example` with safe placeholders, implement fail-fast startup env validation in `apps/api` using Zod, and document local setup in `README.md`.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#15-environment-variables`

## Acceptance Criteria
- [ ] `.env.example` lists `GITHUB_TOKEN`, `GEMINI_API_KEY`, `GEMINI_MODEL`, `SHARE_TOKEN_SECRET`, `WEB_ORIGIN`, `API_BASE_URL`, `NODE_ENV`, `PORT`, and any `VITE_` public vars.
- [ ] `apps/api` validates required env vars on startup and fails fast with a safe message (no secret values logged).
- [ ] `README.md` documents local install, env setup, and dev commands.

## Test Expectations
- [ ] Unit tests verify env validator rejects missing/invalid required variables without leaking values.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

## Phase 1: Shared contract and application foundations

### [T11] Implement common API error and request ID schemas

**Labels:** `phase-1`, `contracts`, `backend`

**Phase:** Phase 1: Shared contract and application foundations  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T07`, `T03`
- **Blocks:** `T14`

## Summary
Implement Zod schemas in `packages/contracts` for standard API error responses, request IDs, and the error code catalogue.

## Reference Docs
- `API-CONTRACT.md#1-api-conventions`
- `API-CONTRACT.md#4-error-format`

## Acceptance Criteria
- [ ] Error response schema includes `error.code`, `error.message`, `error.retryable`, and `requestId`.
- [ ] All error codes from `API-CONTRACT.md` Section 4 are represented as a typed enum/union.
- [ ] Exported from `packages/contracts`.

## Test Expectations
- [ ] Contract unit tests validate valid error payloads and reject malformed ones.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T12] Implement analysis request/result/event Zod schemas

**Labels:** `phase-1`, `contracts`

**Phase:** Phase 1: Shared contract and application foundations  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T07`, `T03`
- **Blocks:** `T19`, `T27`, `T35`, `T40`, `T47`, `T54`

## Summary
Implement Zod schemas in `packages/contracts` for `POST /api/v1/analyses` request, SSE events (`analysis.started`, `analysis.progress`, `analysis.completed`, `analysis.insufficient_data`, `analysis.failed`), and full analysis result.

## Reference Docs
- `API-CONTRACT.md#2-input-normalization`
- `API-CONTRACT.md#3-streaming-response`

## Acceptance Criteria
- [ ] Schemas enforce exact 3 suggestions (1 `best_match` + 2 `close_match`), evidence references, summary stats, and insufficient-data protocol fields per `T03`.
- [ ] Discriminated union covers all SSE event types.
- [ ] Types are inferred directly from Zod schemas.

## Test Expectations
- [ ] Contract tests verify valid and invalid request, event, and result payloads.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T13] Implement share request/result schemas

**Labels:** `phase-1`, `contracts`

**Phase:** Phase 1: Shared contract and application foundations  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T07`, `T03`
- **Blocks:** `T55`

## Summary
Implement Zod schemas in `packages/contracts` for `POST /api/v1/shares` request/response and `GET /api/v1/shares/:token` response.

## Reference Docs
- `API-CONTRACT.md#6-share-api`

## Acceptance Criteria
- [ ] Schemas cover compact share payload, `expiresAt`, `shareUrl`/`token`, and share error codes.
- [ ] Exported from `packages/contracts`.

## Test Expectations
- [ ] Contract unit tests validate share creation and resolution payloads.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T14] Create Express app, middleware, CORS, request IDs and error handler

**Labels:** `phase-1`, `backend`, `security`

**Phase:** Phase 1: Shared contract and application foundations  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T11`
- **Blocks:** `T15`, `T21`

## Summary
Set up Express app factory with request ID generation/propagation, strict CORS (`WEB_ORIGIN`), JSON body parsing with size limits, and centralized safe error handler.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#42-backend`
- `API-CONTRACT.md#1-api-conventions`
- `API-CONTRACT.md#4-error-format`

## Acceptance Criteria
- [ ] Every request gets a unique `requestId` attached to `req`, response header, and error payloads.
- [ ] CORS allows only configured `WEB_ORIGIN`.
- [ ] Unhandled errors return normalized JSON matching `T11` schema without stack traces or secrets in production.

## Test Expectations
- [ ] API tests verify CORS headers, request ID propagation, and normalized 400/404/500 error responses.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T15] Create health endpoint and API smoke test

**Labels:** `phase-1`, `backend`, `testing`

**Phase:** Phase 1: Shared contract and application foundations  
**Priority:** P1 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T14`
- **Blocks:** None (terminal task).

## Summary
Implement `GET /api/v1/health` returning service status and non-sensitive metadata, plus an automated API smoke test.

## Reference Docs
- `API-CONTRACT.md#7-health-endpoint`

## Acceptance Criteria
- [ ] `GET /api/v1/health` returns 200 OK with expected JSON contract.
- [ ] Endpoint exposes no secrets or internal environment details.

## Test Expectations
- [ ] Supertest/HTTP smoke test verifies 200 status and response shape.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T16] Create React app shell, routing and global layout

**Labels:** `phase-1`, `frontend`

**Phase:** Phase 1: Shared contract and application foundations  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T06`
- **Blocks:** `T17`

## Summary
Set up React Router (or route structure) for `/` (analysis page) and `/share/:token` (public share page), plus the global header/footer shell.

## Reference Docs
- `PROJECT-VISION.md#5-v1-user-journey`
- `TECHNICAL-AGREEMENT.md#41-frontend`

## Acceptance Criteria
- [ ] Routes `/` and `/share/:token` render cleanly.
- [ ] Unknown routes show a clean 404 state.
- [ ] Global layout supports header actions and main content container.

## Test Expectations
- [ ] Frontend render tests verify route navigation and 404 fallback.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T17] Create design tokens and Light Mode/Dark Mode toggle

**Labels:** `phase-1`, `frontend`

**Phase:** Phase 1: Shared contract and application foundations  
**Priority:** P1 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T16`
- **Blocks:** `T18`

## Summary
Define semantic CSS design tokens (surfaces, text, borders, accents, status colors) and implement a persistent Light Mode / Dark Mode toggle respecting system preference.

## Reference Docs
- `PROJECT-VISION.md#8-visual-and-interaction-direction`
- `TECHNICAL-AGREEMENT.md#11-light-mode-and-dark-mode`

## Acceptance Criteria
- [ ] All colors use semantic tokens supporting both Light and Dark modes.
- [ ] Theme toggle switches appearance immediately and persists preference.
- [ ] Contrast meets accessibility standards in both modes.

## Test Expectations
- [ ] Component test verifies theme toggle switches class/attribute and persists choice.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T18] Create shared UI primitives and responsive layout foundations

**Labels:** `phase-1`, `frontend`

**Phase:** Phase 1: Shared contract and application foundations  
**Priority:** P1 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T17`
- **Blocks:** `T42`, `T51`

## Summary
Build reusable accessible UI primitives (Button, Card, Input, Badge, Alert/Banner, Collapsible/Accordion, Spinner/Progress) styled with design tokens.

## Reference Docs
- `PROJECT-VISION.md#8-visual-and-interaction-direction`

## Acceptance Criteria
- [ ] Primitives support Light/Dark modes, keyboard navigation, and focus-visible states.
- [ ] Layout containers are responsive across mobile, tablet, and desktop.

## Test Expectations
- [ ] Unit/component tests verify interactive states and accessibility attributes.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

## Phase 2: GitHub profile and repository collection

### [T19] Build GitHub username/profile URL normalization utility

**Labels:** `phase-2`, `contracts`, `backend`, `frontend`

**Phase:** Phase 2: GitHub profile and repository collection  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T12`
- **Blocks:** `T20`

## Summary
Implement a shared normalization/validation utility in `packages/contracts` (or shared helper) that accepts GitHub usernames, `@username`, and `github.com/<username>` URLs and normalizes to a valid GitHub username.

## Reference Docs
- `API-CONTRACT.md#2-input-normalization`
- `PROJECT-VISION.md#51-enter-a-github-profile`

## Acceptance Criteria
- [ ] Handles whitespace, `@` prefix, `http(s)://github.com/<user>`, trailing slashes, and query/hash fragments.
- [ ] Rejects invalid characters, reserved paths, and multi-segment repo URLs with clear error.
- [ ] Used identically by frontend validation and backend request validation.

## Test Expectations
- [ ] Unit tests cover all valid URL/username formats and invalid edge cases.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T20] Build frontend GitHub input and field validation

**Labels:** `phase-2`, `frontend`

**Phase:** Phase 2: GitHub profile and repository collection  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T19`
- **Blocks:** `T43`

## Summary
Create the main GitHub profile input form with inline validation using `T19`, clear helper text, submit button state management, and keyboard submission.

## Reference Docs
- `PROJECT-VISION.md#51-enter-a-github-profile`
- `API-CONTRACT.md#9-frontend-expectations`

## Acceptance Criteria
- [ ] Displays clear inline validation errors before submitting invalid inputs.
- [ ] Prevents duplicate submission while an analysis is in progress.
- [ ] Accessible label, placeholder, and error announcement (`aria-describedby`/`aria-live`).

## Test Expectations
- [ ] Component tests verify valid/invalid input feedback and submit disablement.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T21] Implement secure GitHub API client with backend token

**Labels:** `phase-2`, `backend`, `security`

**Phase:** Phase 2: GitHub profile and repository collection  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T10`, `T14`
- **Blocks:** `T22`, `T26`

## Summary
Create a backend-only GitHub REST/GraphQL client configured with `GITHUB_TOKEN`, request timeouts, User-Agent header, and strict secret-redaction safeguards.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#71-credentials`

## Acceptance Criteria
- [ ] `GITHUB_TOKEN` is read only on the backend and never logged or returned.
- [ ] Client sets explicit per-request timeout.
- [ ] Supports dependency injection/mocking for tests.

## Test Expectations
- [ ] Unit tests verify headers, timeout configuration, and mocked HTTP responses.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T22] Retrieve public profile and paginate public repositories

**Labels:** `phase-2`, `backend`

**Phase:** Phase 2: GitHub profile and repository collection  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T21`
- **Blocks:** `T23`

## Summary
Fetch the target user's public GitHub profile and paginate through all owned public repositories (bounded by reasonable pagination/time caps).

## Reference Docs
- `TECHNICAL-AGREEMENT.md#72-pagination-and-selection`
- `PROJECT-VISION.md#61-repository-eligibility`

## Acceptance Criteria
- [ ] Fetches public profile metadata (username, name, bio, public repo count).
- [ ] Paginates all public owned repositories instead of stopping at page 1.
- [ ] Handles non-existent user (`404`) and empty repository lists cleanly.

## Test Expectations
- [ ] Integration tests with mocked multi-page GitHub responses verify full pagination.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T23] Filter forks while retaining archived repositories

**Labels:** `phase-2`, `backend`

**Phase:** Phase 2: GitHub profile and repository collection  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T22`
- **Blocks:** `T24`

## Summary
Filter the fetched repository list to include only owned, non-fork public repositories while explicitly retaining archived repositories.

## Reference Docs
- `PROJECT-VISION.md#61-repository-eligibility`
- `TECHNICAL-AGREEMENT.md#72-pagination-and-selection`

## Acceptance Criteria
- [ ] Forked repositories (`fork === true`) are excluded.
- [ ] Archived repositories (`archived === true`, `fork === false`) are retained.
- [ ] Counts of total fetched vs eligible repositories are tracked for summary stats.

## Test Expectations
- [ ] Unit tests verify fork exclusion and archived repository retention.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T24] Implement repository ranking and maximum-30 selector

**Labels:** `phase-2`, `backend`

**Phase:** Phase 2: GitHub profile and repository collection  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T23`
- **Blocks:** `T25`, `T32`

## Summary
Implement a deterministic, documented ranking function using multiple signals (recency, substance/size, description/README/topics) to select at most 30 repositories.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#72-pagination-and-selection`
- `PROJECT-VISION.md#61-repository-eligibility`

## Acceptance Criteria
- [ ] Selects at most 30 repositories.
- [ ] Does not rely solely on stars, raw commit count, or language bytes.
- [ ] Deterministic tie-breaking produces identical output for identical input snapshots.
- [ ] Scoring signals and tie-breakers are documented in code.

## Test Expectations
- [ ] Unit tests verify <=30 cap, deterministic ordering, and multi-signal ranking.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T25] Implement bounded README, manifest and selected-source inspection

**Labels:** `phase-2`, `backend`, `security`

**Phase:** Phase 2: GitHub profile and repository collection  
**Priority:** P0 | **Estimate:** L | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T24`
- **Blocks:** `T26`, `T27`

## Summary
Inspect selected repositories with strict allowlists and byte/count/time caps for READMEs, package/dependency manifests, and representative source files, treating all repo contents as untrusted data.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#73-bounded-inspection`
- `PROJECT-VISION.md#62-repository-inspection`

## Acceptance Criteria
- [ ] Enforces explicit limits: max files per repo, max bytes per file, max bytes per repo, max total bytes, max README size, max manifest count, and total inspection time budget.
- [ ] Excludes binaries, minified bundles, `node_modules`/vendored dirs, and secret files (`.env`, keys).
- [ ] Handles missing READMEs or empty repos gracefully.

## Test Expectations
- [ ] Unit tests verify byte/file/time limits and exclusion of binaries/vendored/secret paths.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T26] Add GitHub rate-limit, timeout and upstream error handling

**Labels:** `phase-2`, `backend`

**Phase:** Phase 2: GitHub profile and repository collection  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T21`, `T25`
- **Blocks:** `T39`

## Summary
Normalize GitHub HTTP errors (404 user not found, 403/429 rate limits, 5xx upstream errors, timeouts) into stable internal error codes.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#74-github-errors`
- `API-CONTRACT.md#4-error-format`

## Acceptance Criteria
- [ ] Distinguishes user-not-found, rate-limited, timeout, and upstream-unavailable.
- [ ] Marks retryable vs non-retryable accurately.
- [ ] Never leaks `GITHUB_TOKEN` or raw upstream headers.

## Test Expectations
- [ ] Unit/integration tests simulate 404, 403 rate-limit, 429, 502, and timeout errors.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

## Phase 3: Evidence extraction and quality policy

### [T27] Define evidence data model and provenance references

**Labels:** `phase-3`, `backend`, `contracts`

**Phase:** Phase 3: Evidence extraction and quality policy  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T12`, `T25`
- **Blocks:** `T28`, `T29`, `T34`

## Summary
Define the internal evidence item structure with stable deterministic IDs, category, label, and source provenance (repository name, file path/source kind).

## Reference Docs
- `TECHNICAL-AGREEMENT.md#81-deterministic-evidence-first`
- `PROJECT-VISION.md#63-evidence-extraction`

## Acceptance Criteria
- [ ] Every evidence item has a stable unique ID (e.g. `ev_...`) and provenance reference.
- [ ] Evidence model aligns with `packages/contracts` result evidence references.

## Test Expectations
- [ ] Unit tests verify deterministic ID generation and provenance structure.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T28] Extract language, framework and dependency evidence

**Labels:** `phase-3`, `backend`

**Phase:** Phase 3: Evidence extraction and quality policy  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T27`
- **Blocks:** `T30`

## Summary
Extract deterministic evidence for languages, frameworks, and key dependencies from manifests (`package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, etc.) and config files—never inferring frameworks from language alone.

## Reference Docs
- `PROJECT-VISION.md#63-evidence-extraction`
- `TECHNICAL-AGREEMENT.md#81-deterministic-evidence-first`

## Acceptance Criteria
- [ ] Framework claims require direct manifest/config/import evidence.
- [ ] Each extracted item links back to the exact repository and manifest/source file.

## Test Expectations
- [ ] Fixture tests across Node/TS, Python, Go, and Rust manifests verify accurate extraction.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T29] Extract project-type and implementation-pattern evidence

**Labels:** `phase-3`, `backend`

**Phase:** Phase 3: Evidence extraction and quality policy  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T27`
- **Blocks:** `T30`

## Summary
Extract deterministic signals for project types (CLI, web app, API service, library, tooling, data/ML) and implementation patterns (testing, CI workflows, containerization, docs).

## Reference Docs
- `PROJECT-VISION.md#63-evidence-extraction`
- `TECHNICAL-AGREEMENT.md#81-deterministic-evidence-first`

## Acceptance Criteria
- [ ] Extracts signals from directory structure, CI files, Dockerfiles, test configs, and README cues.
- [ ] Every signal carries repository and source provenance.

## Test Expectations
- [ ] Unit tests verify extraction on representative repository structure fixtures.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T30] Implement evidence consolidation and duplicate reduction

**Labels:** `phase-3`, `backend`

**Phase:** Phase 3: Evidence extraction and quality policy  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T28`, `T29`
- **Blocks:** `T31`, `T32`, `T36`, `T50`

## Summary
Deduplicate and consolidate overlapping evidence items across repositories while preserving multi-repo provenance counts and bounded prompt payload size.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#81-deterministic-evidence-first`

## Acceptance Criteria
- [ ] Duplicate evidence across repos is merged with aggregated repository references.
- [ ] Output is deterministic and bounded for Gemini prompt consumption.

## Test Expectations
- [ ] Unit tests verify deduplication, provenance preservation, and deterministic ordering.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T31] Define and implement insufficient-evidence threshold

**Labels:** `phase-3`, `backend`

**Phase:** Phase 3: Evidence extraction and quality policy  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T30`
- **Blocks:** `T32`, `T39`, `T44`, `T51`

## Summary
Define and implement measurable thresholds (minimum eligible repos, minimum evidence items/signals) to detect when a profile has insufficient public evidence.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#9-insufficient-data-behavior`
- `PROJECT-VISION.md#54-insufficient-evidence`

## Acceptance Criteria
- [ ] Threshold rules are explicitly documented and configurable/testable.
- [ ] Returns structured insufficient-data assessment with human-readable reasons (e.g., 0 public non-fork repos, minimal code/manifests).

## Test Expectations
- [ ] Unit tests verify threshold boundary cases (empty profile, forks-only profile, sparse profile, sufficient profile).

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T32] Build repository selection/evidence fixture tests

**Labels:** `phase-3`, `testing`, `backend`

**Phase:** Phase 3: Evidence extraction and quality policy  
**Priority:** P1 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T24`, `T30`, `T31`
- **Blocks:** `T39`

## Summary
Create comprehensive deterministic fixture tests covering selection + inspection + evidence extraction + insufficient-data evaluation end-to-end without live GitHub calls.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#13-testing-agreement`

## Acceptance Criteria
- [ ] Fixtures cover polyglot developer, frontend specialist, backend/CLI developer, and sparse/forks-only profiles.
- [ ] All assertions pass deterministically in CI.

## Test Expectations
- [ ] Fixture suite runs under `pnpm test` with 0 network calls.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

## Phase 4: Gemini and identity validation

### [T33] Implement configurable Gemini provider adapter

**Labels:** `phase-4`, `backend`, `security`

**Phase:** Phase 4: Gemini and identity validation  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T10`
- **Blocks:** `T34`, `T38`

## Summary
Implement backend Gemini adapter using `GEMINI_API_KEY` and configurable `GEMINI_MODEL` with explicit timeout, zero automatic retries, and clean provider interface for mocking.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#82-gemini-adapter`
- `TECHNICAL-AGREEMENT.md#15-environment-variables`

## Acceptance Criteria
- [ ] Model name is read from `GEMINI_MODEL` env var.
- [ ] No automatic retry loop on failure (user-triggered retry only).
- [ ] `GEMINI_API_KEY` never leaves the backend or appears in logs.

## Test Expectations
- [ ] Unit tests verify adapter configuration, timeout handling, and single-attempt behavior.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T34] Design structured prompt and constrained JSON output

**Labels:** `phase-4`, `backend`

**Phase:** Phase 4: Gemini and identity validation  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T27`, `T33`
- **Blocks:** `T35`, `T38`

## Summary
Design the system/user prompt and JSON schema passed to Gemini so it receives only structured evidence (never raw repos), dynamically generates 3 distinct identities, and cites exact evidence IDs.

## Reference Docs
- `PROJECT-VISION.md#7-identity-generation-requirements`
- `TECHNICAL-AGREEMENT.md#82-gemini-adapter`

## Acceptance Criteria
- [ ] Prompt instructs Gemini to generate 1 Best Match + 2 Close Matches with dynamic, non-canned titles.
- [ ] Prompt forbids inventing evidence IDs or making unsupported claims.
- [ ] Uses structured JSON output mode.

## Test Expectations
- [ ] Unit tests verify prompt payload size bounds and absence of raw repo dumps.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T35] Implement strict three-suggestion schema validation

**Labels:** `phase-4`, `backend`, `contracts`

**Phase:** Phase 4: Gemini and identity validation  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T12`, `T34`
- **Blocks:** `T36`, `T37`, `T38`

## Summary
Validate raw Gemini JSON output against the strict 3-suggestion schema (exactly 1 Best Match, 2 Close Matches, distinct titles, required fields).

## Reference Docs
- `TECHNICAL-AGREEMENT.md#83-output-validation`
- `API-CONTRACT.md#33-analysiscompleted`

## Acceptance Criteria
- [ ] Rejects responses with != 3 suggestions, wrong roles, duplicate titles, or missing required fields.
- [ ] Produces clear internal validation error on failure.

## Test Expectations
- [ ] Unit tests cover valid output and each invalid structural case.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T36] Validate evidence references and reject unsupported references/claims

**Labels:** `phase-4`, `backend`

**Phase:** Phase 4: Gemini and identity validation  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T30`, `T35`
- **Blocks:** `T37`, `T38`

## Summary
Cross-check every evidence ID referenced in Gemini's suggestions against the actual evidence set produced in Phase 3, rejecting hallucinated or empty evidence links.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#83-output-validation`
- `PROJECT-VISION.md#74-validation-and-user-retry`

## Acceptance Criteria
- [ ] Every suggestion must cite at least one valid evidence ID from the current analysis.
- [ ] Any unknown/hallucinated evidence ID causes validation failure.

## Test Expectations
- [ ] Unit tests verify acceptance of valid IDs and rejection of unknown/empty evidence references.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T37] Implement AI failure normalization and user-triggered retry semantics

**Labels:** `phase-4`, `backend`

**Phase:** Phase 4: Gemini and identity validation  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T35`, `T36`
- **Blocks:** `T38`, `T39`, `T45`

## Summary
Normalize Gemini API errors, timeouts, and validation rejections into stable `analysis.failed` error codes with `retryable: true` and no silent backend retries.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#6-one-request-streaming-analysis`
- `API-CONTRACT.md#35-analysisfailed`

## Acceptance Criteria
- [ ] AI timeouts, upstream errors, and invalid-output errors map to stable contract error codes.
- [ ] Server never retries Gemini automatically.

## Test Expectations
- [ ] Unit tests verify error mapping and confirm Gemini adapter is called at most once per request.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T38] Add mocked Gemini fixtures and invalid-output tests

**Labels:** `phase-4`, `testing`, `backend`

**Phase:** Phase 4: Gemini and identity validation  
**Priority:** P1 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T33`, `T34`, `T35`, `T36`, `T37`
- **Blocks:** `T39`

## Summary
Build mocked Gemini fixture suite testing valid responses, malformed JSON, wrong suggestion counts, duplicate titles, and hallucinated evidence IDs.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#13-testing-agreement`

## Acceptance Criteria
- [ ] Tests run deterministically without live Gemini API calls.
- [ ] Covers all failure modes in `T35`–`T37`.

## Test Expectations
- [ ] All mocked Gemini tests pass in CI.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

## Phase 5: Streaming orchestration and frontend analysis experience

### [T39] Implement analysis orchestration service

**Labels:** `phase-5`, `backend`

**Phase:** Phase 5: Streaming orchestration and frontend analysis experience  
**Priority:** P0 | **Estimate:** L | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T26`, `T31`, `T32`, `T37`, `T38`
- **Blocks:** `T40`, `T62`

## Summary
Orchestrate the full single-request pipeline: validate input -> fetch profile/repos -> rank/select -> bounded inspect -> extract evidence -> check threshold -> call Gemini -> validate -> sign result, emitting real progress callbacks and supporting AbortSignal.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#43-data-flow`
- `TECHNICAL-AGREEMENT.md#6-one-request-streaming-analysis`

## Acceptance Criteria
- [ ] Emits real stage progress events at each pipeline step.
- [ ] Short-circuits with insufficient-data state when below threshold (unless user confirmed continuation per `T03`).
- [ ] Supports `AbortSignal` to stop work on client disconnect.
- [ ] Attaches backend-signed integrity/share payload metadata to completed result.

## Test Expectations
- [ ] Integration tests with mocked GitHub + Gemini verify happy path, insufficient-data path, failure path, and abort.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T40] Implement POST /api/v1/analyses SSE response

**Labels:** `phase-5`, `backend`

**Phase:** Phase 5: Streaming orchestration and frontend analysis experience  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T39`, `T12`
- **Blocks:** `T41`, `T44`, `T46`, `T62`

## Summary
Implement `POST /api/v1/analyses` route streaming `text/event-stream` events (`analysis.started`, `analysis.progress`, and terminal `analysis.completed` / `analysis.insufficient_data` / `analysis.failed`).

## Reference Docs
- `API-CONTRACT.md#3-streaming-response`
- `API-CONTRACT.md#10-backend-expectations`

## Acceptance Criteria
- [ ] Sets `Content-Type: text/event-stream`, `Cache-Control: no-cache`, `Connection: keep-alive`, and anti-buffering headers.
- [ ] Validates request body with Zod before starting stream (returns 400 JSON on invalid input).
- [ ] Always emits exactly one terminal event before closing stream.

## Test Expectations
- [ ] API integration tests verify headers, SSE event framing, 400 validation, and terminal events.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T41] Implement incremental SSE parser for POST fetch stream

**Labels:** `phase-5`, `frontend`

**Phase:** Phase 5: Streaming orchestration and frontend analysis experience  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T40`
- **Blocks:** `T42`, `T43`, `T46`

## Summary
Build a frontend `fetch` + `ReadableStream` incremental SSE parser that handles chunk boundaries, multiple events per chunk, `AbortController`, and validates each parsed event with `packages/contracts`.

## Reference Docs
- `API-CONTRACT.md#3-streaming-response`
- `API-CONTRACT.md#9-frontend-expectations`

## Acceptance Criteria
- [ ] Handles events split across TCP/stream chunks and multiple events in one chunk.
- [ ] Does not treat HTTP 200 alone as success; requires a valid terminal event.
- [ ] Surfaces stream interruption if stream ends without a terminal event.

## Test Expectations
- [ ] Unit tests feed split chunks, multi-event chunks, malformed events, and premature EOF.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T42] Build analysis progress UI and real stage mapping

**Labels:** `phase-5`, `frontend`

**Phase:** Phase 5: Streaming orchestration and frontend analysis experience  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T41`, `T18`
- **Blocks:** `T43`, `T46`

## Summary
Create the live analysis progress component displaying real backend stage updates, repo/inspection counts when available, and a cancel action.

## Reference Docs
- `PROJECT-VISION.md#53-show-progress`
- `API-CONTRACT.md#32-analysisprogress`

## Acceptance Criteria
- [ ] Maps real `analysis.progress` stages to clear, honest UI steps (no fake timers).
- [ ] Provides accessible live status updates (`aria-live`).
- [ ] Works cleanly in Light and Dark modes.

## Test Expectations
- [ ] Component tests verify stage transitions and cancel button callback.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T43] Connect input form to analysis stream and terminal states

**Labels:** `phase-5`, `frontend`

**Phase:** Phase 5: Streaming orchestration and frontend analysis experience  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T20`, `T41`, `T42`
- **Blocks:** `T45`, `T46`, `T47`, `T52`, `T61`

## Summary
Wire the GitHub input form (`T20`) to `POST /api/v1/analyses` via the SSE parser (`T41`) and manage UI state machine (idle -> streaming -> completed / insufficient_data / failed).

## Reference Docs
- `PROJECT-VISION.md#52-submit-one-analysis-request`
- `API-CONTRACT.md#9-frontend-expectations`

## Acceptance Criteria
- [ ] One submit triggers exactly one `POST /api/v1/analyses` request.
- [ ] UI transitions cleanly based on terminal SSE events.

## Test Expectations
- [ ] Integration tests with mocked fetch stream verify full state transitions.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T44] Implement insufficient-data user decision flow

**Labels:** `phase-5`, `frontend`, `backend`

**Phase:** Phase 5: Streaming orchestration and frontend analysis experience  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T31`, `T40`
- **Blocks:** `T46`, `T61`, `T62`

## Summary
Implement the agreed Section 5 insufficient-data protocol end-to-end: show honest insufficient-evidence explanation and allow the user to either enter another profile or explicitly proceed/confirm.

## Reference Docs
- `API-CONTRACT.md#34-analysisinsufficientdata`
- `API-CONTRACT.md#5-insufficient-data-decision-required-protocol-choice`

## Acceptance Criteria
- [ ] Matches the exact protocol chosen in `T03`.
- [ ] Clearly explains why evidence was insufficient without fabricating confident identities.

## Test Expectations
- [ ] Frontend and backend tests verify both declining and continuing after insufficient-data.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T45] Implement terminal error display and Try Again action

**Labels:** `phase-5`, `frontend`

**Phase:** Phase 5: Streaming orchestration and frontend analysis experience  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T37`, `T43`
- **Blocks:** `T46`, `T61`

## Summary
Display clear, user-friendly error messages for `analysis.failed` (and HTTP errors) with a user-triggered 'Try Again' action that sends a fresh analysis request when retryable.

## Reference Docs
- `PROJECT-VISION.md#74-validation-and-user-retry`
- `TECHNICAL-AGREEMENT.md#6-one-request-streaming-analysis`

## Acceptance Criteria
- [ ] Shows actionable message for user-not-found, rate-limit, AI failure, and stream error.
- [ ] 'Try Again' initiates a new request only when clicked by the user.

## Test Expectations
- [ ] Component tests verify error rendering and Try Again triggering a new request.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T46] Add cancellation, disconnect and stream interruption handling

**Labels:** `phase-5`, `frontend`, `backend`

**Phase:** Phase 5: Streaming orchestration and frontend analysis experience  
**Priority:** P1 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T40`, `T41`, `T42`, `T43`, `T44`, `T45`
- **Blocks:** `T61`, `T62`

## Summary
Ensure user cancellation, route navigation, or network drops abort the fetch stream on the frontend and clean up in-flight GitHub/Gemini work on the backend.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#6-one-request-streaming-analysis`

## Acceptance Criteria
- [ ] Canceling in UI aborts `AbortController` and resets state cleanly.
- [ ] Backend listens to `req.on('close')` and aborts downstream work without unhandled promise rejections.

## Test Expectations
- [ ] Tests verify frontend abort cleanup and backend close-event abort propagation.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

## Phase 6: Results and methodology experience

### [T47] Build Best Match result presentation

**Labels:** `phase-6`, `frontend`

**Phase:** Phase 6: Results and methodology experience  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T12`, `T43`
- **Blocks:** `T48`, `T49`, `T50`, `T52`, `T53`, `T54`, `T61`

## Summary
Create the primary Best Match result card highlighting the top dynamic identity title, summary, rationale, and key supporting signals without overstating certainty.

## Reference Docs
- `PROJECT-VISION.md#55-reveal-the-result`
- `PROJECT-VISION.md#73-required-fields-per-suggestion`

## Acceptance Criteria
- [ ] Displays Best Match title, summary, rationale, and linked evidence count.
- [ ] Visually distinct from Close Matches while maintaining honest tone.

## Test Expectations
- [ ] Component test verifies Best Match renders all required fields.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T48] Build Close Match cards and responsive result layout

**Labels:** `phase-6`, `frontend`

**Phase:** Phase 6: Results and methodology experience  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T47`
- **Blocks:** `T53`, `T61`

## Summary
Render the two Close Match identity cards alongside the Best Match in a responsive layout.

## Reference Docs
- `PROJECT-VISION.md#72-exactly-three-suggestions`
- `PROJECT-VISION.md#8-visual-and-interaction-direction`

## Acceptance Criteria
- [ ] Exactly 3 suggestions rendered in order (1 Best Match + 2 Close Matches).
- [ ] Layout adapts cleanly from mobile to desktop.

## Test Expectations
- [ ] Component test verifies 3-card ordering and content.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T49] Build expandable evidence view

**Labels:** `phase-6`, `frontend`

**Phase:** Phase 6: Results and methodology experience  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T47`
- **Blocks:** `T53`, `T61`

## Summary
Build an expandable/collapsible evidence section on each identity card showing the exact evidence items, repository names, and source kinds supporting that identity.

## Reference Docs
- `PROJECT-VISION.md#55-reveal-the-result`
- `PROJECT-VISION.md#63-evidence-extraction`

## Acceptance Criteria
- [ ] Users can expand/collapse supporting evidence per suggestion.
- [ ] Each evidence item displays its label and source provenance (repo + file/kind).

## Test Expectations
- [ ] Component test verifies expand/collapse interaction and provenance rendering.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T50] Build analysis summary and repository statistics

**Labels:** `phase-6`, `frontend`

**Phase:** Phase 6: Results and methodology experience  
**Priority:** P1 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T30`, `T47`
- **Blocks:** `T53`, `T61`

## Summary
Display analyzed profile header and consistent repository statistics (total public repos, eligible non-fork repos, inspected repos up to 30, archived count).

## Reference Docs
- `PROJECT-VISION.md#55-reveal-the-result`
- `API-CONTRACT.md#33-analysiscompleted`

## Acceptance Criteria
- [ ] Counts match backend summary payload exactly.
- [ ] Includes link to the analyzed GitHub profile.

## Test Expectations
- [ ] Component test verifies statistics rendering and profile link.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T51] Build expandable methodology and limitations section

**Labels:** `phase-6`, `frontend`

**Phase:** Phase 6: Results and methodology experience  
**Priority:** P1 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T01`, `T31`, `T18`
- **Blocks:** `T53`, `T61`

## Summary
Add an accessible expandable 'How this works & limitations' section explaining public-only scope, fork exclusion, 30-repo cap, deterministic evidence, and AI limitations.

## Reference Docs
- `PROJECT-VISION.md#11-non-goals-and-honest-limitations`

## Acceptance Criteria
- [ ] Discoverable on the analysis/results view without cluttering the primary result.
- [ ] Accurately reflects V1 scope and limitations.

## Test Expectations
- [ ] Component test verifies toggle behavior.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T52] Add regeneration flow and generated-at timestamp

**Labels:** `phase-6`, `frontend`

**Phase:** Phase 6: Results and methodology experience  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T43`, `T47`
- **Blocks:** `T53`, `T61`

## Summary
Display the `generatedAt` timestamp on results and provide a 'Regenerate' action that triggers a fresh analysis request.

## Reference Docs
- `PROJECT-VISION.md#56-regenerate`

## Acceptance Criteria
- [ ] Timestamp is formatted clearly in local/readable format.
- [ ] Clicking Regenerate initiates a new `POST /api/v1/analyses` request for the current profile.

## Test Expectations
- [ ] Component test verifies timestamp display and regenerate triggering a fresh request.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T53] Accessibility and Light/Dark Mode review for all states

**Labels:** `phase-6`, `frontend`, `testing`

**Phase:** Phase 6: Results and methodology experience  
**Priority:** P1 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T47`, `T48`, `T49`, `T50`, `T51`, `T52`
- **Blocks:** `T61`

## Summary
Audit and fix keyboard navigation, ARIA attributes, color contrast, and responsive behavior across all UI states (idle, loading, insufficient-data, error, results) in both Light and Dark modes.

## Reference Docs
- `PROJECT-VISION.md#8-visual-and-interaction-direction`
- `TECHNICAL-AGREEMENT.md#11-light-mode-and-dark-mode`

## Acceptance Criteria
- [ ] All interactive controls are keyboard accessible with visible focus indicators.
- [ ] No contrast or layout regressions in Light or Dark mode across mobile and desktop.

## Test Expectations
- [ ] Automated accessibility checks (e.g., vitest-axe or equivalent) and manual keyboard checklist pass.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

## Phase 7: Public seven-day sharing

### [T54] Define compact share-safe result projection and size budget

**Labels:** `phase-7`, `contracts`, `backend`, `security`

**Phase:** Phase 7: Public seven-day sharing  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T12`, `T47`
- **Blocks:** `T55`

## Summary
Define the minimal share-safe projection of an analysis result and enforce a strict byte-size budget so signed share tokens remain URL-safe without a database.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#102-stateless-signed-token`
- `API-CONTRACT.md#6-share-api`

## Acceptance Criteria
- [ ] Projection includes only approved public fields (profile handle, generatedAt, 3 suggestions, compact summary).
- [ ] Enforces maximum payload byte budget and rejects oversized payloads cleanly.

## Test Expectations
- [ ] Unit tests verify projection stripping and size-budget enforcement.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T55] Implement signed stateless token creation and verification

**Labels:** `phase-7`, `backend`, `security`

**Phase:** Phase 7: Public seven-day sharing  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T13`, `T54`
- **Blocks:** `T56`, `T57`, `T60`

## Summary
Implement HMAC-SHA256 (or equivalent) versioned, compressed, URL-safe token signing and verification using `SHARE_TOKEN_SECRET` with a strict 7-day expiry.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#102-stateless-signed-token`
- `API-CONTRACT.md#63-token-requirements`

## Acceptance Criteria
- [ ] Token includes version, `iat`, and `exp` (`iat + 7 days`).
- [ ] Constant-time signature verification.
- [ ] Rejects tampered, malformed, unsupported-version, and expired tokens.

## Test Expectations
- [ ] Unit tests cover sign/verify roundtrip, tampering, expiry, and version mismatch.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T56] Implement POST /api/v1/shares

**Labels:** `phase-7`, `backend`, `security`

**Phase:** Phase 7: Public seven-day sharing  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T55`
- **Blocks:** `T59`, `T60`, `T62`

## Summary
Implement `POST /api/v1/shares` endpoint that verifies the backend-issued analysis signature (preventing arbitrary forged payloads), creates a 7-day signed share token, and returns the share URL and `expiresAt`.

## Reference Docs
- `API-CONTRACT.md#61-create-share`

## Acceptance Criteria
- [ ] Verifies analysis result signature before issuing share token.
- [ ] Rejects oversized payloads with clear error code.
- [ ] Returns `token`, `shareUrl`, and `expiresAt`.

## Test Expectations
- [ ] API tests verify valid share creation, forged-result rejection, and oversized payload rejection.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T57] Implement GET /api/v1/shares/:token

**Labels:** `phase-7`, `backend`

**Phase:** Phase 7: Public seven-day sharing  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T55`
- **Blocks:** `T58`, `T60`, `T62`

## Summary
Implement `GET /api/v1/shares/:token` to verify the signed token, enforce 7-day server-side expiry, and return the shared result payload.

## Reference Docs
- `API-CONTRACT.md#62-resolve-share`

## Acceptance Criteria
- [ ] Returns 200 with shared result and `expiresAt` for valid tokens.
- [ ] Returns distinct normalized errors for expired vs invalid/tampered tokens.

## Test Expectations
- [ ] API tests verify valid resolution, expired token error, and tampered token error.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T58] Build public share page and expired/invalid states

**Labels:** `phase-7`, `frontend`

**Phase:** Phase 7: Public seven-day sharing  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T57`
- **Blocks:** `T59`, `T60`

## Summary
Build `/share/:token` page that fetches `GET /api/v1/shares/:token`, renders the read-only shared result with expiry notice, and handles expired/invalid links gracefully with a CTA to run a new analysis.

## Reference Docs
- `PROJECT-VISION.md#57-share`
- `API-CONTRACT.md#62-resolve-share`

## Acceptance Criteria
- [ ] Displays shared identities, summary, and expiry date.
- [ ] Shows dedicated, helpful states for expired and invalid links.
- [ ] Supports Light and Dark modes.

## Test Expectations
- [ ] Component tests verify loading, valid share render, expired state, and invalid state.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T59] Add public-sharing warning, copy-link action and expiry display

**Labels:** `phase-7`, `frontend`

**Phase:** Phase 7: Public seven-day sharing  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T56`, `T58`
- **Blocks:** `T60`

## Summary
Add Share action on the results page that clearly warns the user that the link is public to anyone for 7 days and non-revocable, calls `POST /api/v1/shares`, and provides a copy-link button.

## Reference Docs
- `PROJECT-VISION.md#57-share`
- `TECHNICAL-AGREEMENT.md#104-public-means-public`

## Acceptance Criteria
- [ ] Displays clear public-link and 7-day expiry notice before/on sharing.
- [ ] Copy-link button copies URL and shows confirmation feedback.
- [ ] Regenerating creates a new result/share link without invalidating previous valid links.

## Test Expectations
- [ ] Component tests verify share creation flow, warning text, and clipboard copy feedback.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T60] Test tampering, expiry, size limits and token versioning

**Labels:** `phase-7`, `testing`, `security`

**Phase:** Phase 7: Public seven-day sharing  
**Priority:** P1 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T55`, `T56`, `T57`, `T58`, `T59`
- **Blocks:** `T62`

## Summary
Add dedicated security and edge-case test suite for stateless share tokens (bit-flip tampering, clock-skew/expiry boundary, oversized payload, wrong secret, and token version bumps).

## Reference Docs
- `TECHNICAL-AGREEMENT.md#10-share-links-without-a-database`
- `TECHNICAL-AGREEMENT.md#13-testing-agreement`

## Acceptance Criteria
- [ ] All tampering, expiry, size-limit, and versioning scenarios are covered by automated tests.
- [ ] No database dependency exists.

## Test Expectations
- [ ] All share security tests pass in CI.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

## Phase 8: Hardening, deployment and release

### [T61] Add frontend form, stream and result tests

**Labels:** `phase-8`, `testing`, `frontend`

**Phase:** Phase 8: Hardening, deployment and release  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T43`, `T44`, `T45`, `T46`, `T47`, `T48`, `T49`, `T50`, `T51`, `T52`, `T53`
- **Blocks:** `T63`

## Summary
Ensure comprehensive frontend test coverage across form validation, SSE streaming, insufficient-data flow, error/retry, results/evidence, regenerate, and sharing.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#13-testing-agreement`

## Acceptance Criteria
- [ ] All critical frontend flows have automated tests.
- [ ] Tests run deterministically without live backend/network calls.

## Test Expectations
- [ ] `pnpm --filter web test` passes with 0 skipped assertions.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T62] Add backend integration and failure-path tests

**Labels:** `phase-8`, `testing`, `backend`

**Phase:** Phase 8: Hardening, deployment and release  
**Priority:** P0 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T39`, `T40`, `T44`, `T46`, `T56`, `T57`, `T60`
- **Blocks:** `T63`

## Summary
Ensure full backend integration test coverage for all API endpoints, SSE contract compliance, GitHub/Gemini failure paths, and share verification.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#13-testing-agreement`
- `API-CONTRACT.md#11-contract-acceptance-tests`

## Acceptance Criteria
- [ ] All endpoints and error codes in `API-CONTRACT.md` are tested.
- [ ] No live GitHub or Gemini API calls required.

## Test Expectations
- [ ] `pnpm --filter api test` passes with 0 skipped assertions.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T63] Add end-to-end critical-flow smoke test

**Labels:** `phase-8`, `testing`

**Phase:** Phase 8: Hardening, deployment and release  
**Priority:** P1 | **Estimate:** M | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T61`, `T62`
- **Blocks:** `T64`, `T65`

## Summary
Add an automated end-to-end smoke test running the built web + api apps together (with mocked external GitHub/Gemini providers) through submit -> stream -> results -> share -> open share link.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#13-testing-agreement`

## Acceptance Criteria
- [ ] E2E smoke test exercises real HTTP/SSE between `apps/web` and `apps/api`.
- [ ] Verifies critical user journey end-to-end.

## Test Expectations
- [ ] E2E smoke test passes locally and in CI.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T64] Configure Vercel frontend deployment

**Labels:** `phase-8`, `infra`, `frontend`

**Phase:** Phase 8: Hardening, deployment and release  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T09`, `T63`
- **Blocks:** `T66`, `T68`

## Summary
Configure Vercel deployment for `apps/web` with SPA rewrite rules (`/share/:token`), `VITE_API_BASE_URL` pointing to Render API, and zero backend secrets.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#2-agreed-stack`
- `TECHNICAL-AGREEMENT.md#14-quality-gates-and-cicd`

## Acceptance Criteria
- [ ] Vercel builds `apps/web` from monorepo cleanly.
- [ ] SPA routing works on direct navigation to `/share/:token`.
- [ ] No secret environment variables exist in Vercel.

## Test Expectations
- [ ] Verify live Vercel URL loads app and routes cleanly.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T65] Configure Render API deployment and secrets

**Labels:** `phase-8`, `infra`, `backend`, `security`

**Phase:** Phase 8: Hardening, deployment and release  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T09`, `T63`
- **Blocks:** `T66`, `T67`, `T68`

## Summary
Configure Render deployment for `apps/api` with all required secrets (`GITHUB_TOKEN`, `GEMINI_API_KEY`, `GEMINI_MODEL`, `SHARE_TOKEN_SECRET`, `WEB_ORIGIN`) and health check.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#2-agreed-stack`
- `TECHNICAL-AGREEMENT.md#15-environment-variables`

## Acceptance Criteria
- [ ] Render builds and starts `apps/api` cleanly.
- [ ] `GET /api/v1/health` returns 200 in production.
- [ ] `WEB_ORIGIN` matches the deployed Vercel origin.

## Test Expectations
- [ ] Verify `/api/v1/health` responds 200 on Render URL.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T66] Verify production CORS, streaming, timeout and buffering behavior

**Labels:** `phase-8`, `infra`, `testing`

**Phase:** Phase 8: Hardening, deployment and release  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T64`, `T65`
- **Blocks:** `T68`

## Summary
Verify live Vercel -> Render SSE streaming delivers incremental progress events without proxy buffering, premature timeouts, or CORS failures.

## Reference Docs
- `README.md#important-decisions-to-resolve-before-implementation`
- `TECHNICAL-AGREEMENT.md#appendix-a----important-implementation-caveats`

## Acceptance Criteria
- [ ] Progress events arrive incrementally in the browser on production.
- [ ] CORS allows Vercel origin and blocks unauthorized origins.
- [ ] Share creation and resolution work end-to-end in production.

## Test Expectations
- [ ] Manual/automated smoke run against production URLs confirms incremental SSE delivery.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T67] Add monitoring-safe logs and production error diagnostics

**Labels:** `phase-8`, `backend`, `security`

**Phase:** Phase 8: Hardening, deployment and release  
**Priority:** P1 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T65`
- **Blocks:** `T68`

## Summary
Ensure structured production logging includes `requestId`, stage timings, and normalized error codes while strictly redacting tokens, API keys, and repository contents.

## Reference Docs
- `TECHNICAL-AGREEMENT.md#12-security-privacy-and-reliability`

## Acceptance Criteria
- [ ] Logs contain `requestId`, status, duration, and error code.
- [ ] No `GITHUB_TOKEN`, `GEMINI_API_KEY`, `SHARE_TOKEN_SECRET`, or raw repo content ever appears in logs.

## Test Expectations
- [ ] Unit test verifies log redaction of sensitive fields.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T68] Complete README, setup guide and release checklist

**Labels:** `phase-8`, `docs`

**Phase:** Phase 8: Hardening, deployment and release  
**Priority:** P1 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T64`, `T65`, `T66`, `T67`
- **Blocks:** `T69`

## Summary
Update `README.md` with complete architecture overview, local setup, env var documentation, deployment guide, and V1 release checklist.

## Reference Docs
- `README.md`
- `TECHNICAL-AGREEMENT.md#18-definition-of-done`

## Acceptance Criteria
- [ ] A new developer can clone, configure `.env`, run tests, and deploy using `README.md` alone.
- [ ] All V1 Definition of Done items are verified.

## Test Expectations
- [ ] Both partners verify setup instructions against a fresh environment.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._

### [T69] Final acceptance review and V1 release

**Labels:** `phase-8`, `docs`, `priority:high`

**Phase:** Phase 8: Hardening, deployment and release  
**Priority:** P0 | **Estimate:** S | **Assignee:** Unassigned

## Dependencies
- **Blocked by (must be merged first):** `T68`
- **Blocks:** None (terminal task).

## Summary
Both partners perform final end-to-end acceptance review against `PROJECT-VISION.md` success criteria and tag the V1 release.

## Reference Docs
- `PROJECT-VISION.md#10-success-criteria`
- `TECHNICAL-AGREEMENT.md#18-definition-of-done`

## Acceptance Criteria
- [ ] All V1 success criteria in `PROJECT-VISION.md` Section 10 are met.
- [ ] All P0/P1 issues (`T01`–`T68`) are closed and merged.
- [ ] Both partners approve V1 release and create `v1.0.0` tag.

## Test Expectations
- [ ] Final production walkthrough signed off by both partners.

---
_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._
