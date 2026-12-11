# DevIdentity --- Product Vision

**Version:** 1.0\
**Status:** Agreed V1 baseline\
**Project partners:** Ebba and Eyu\
**Ownership:** 50% Ebba / 50% Eyu\
**Last updated:** 18 November 2026

------------------------------------------------------------------------

## 1. Product summary

### Product statement

**DevIdentity helps developers discover how their public GitHub work
represents them professionally.** A user provides their GitHub username
or profile URL. DevIdentity analyzes a carefully selected set of public
repositories, extracts evidence about technologies and development
patterns, and uses Google Gemini to generate exactly three personalized
developer identities:

1.  **Best Match** --- the identity most strongly supported by the
    available evidence.
2.  **Close Match 1** --- a credible alternative.
3.  **Close Match 2** --- another credible alternative.

Each suggestion includes a title, explanation, confidence assessment,
and supporting evidence. The experience combines an engaging identity
reveal with a professional, transparent assessment report.

### Core promise

Turn public GitHub work into useful, explainable professional
positioning --- without pretending that a GitHub profile proves a
person's complete skill, experience, or competence.

## 2. Problem and opportunity

Developers often know the technologies they have used but struggle to
describe the professional identity their work demonstrates. Broad labels
such as "Frontend Developer" or "Full-Stack Developer" can be generic,
while highly specific labels can sound impressive without being
supported by actual work.

DevIdentity addresses this by: - examining evidence across real projects
rather than relying only on a user's self-description; - identifying
recurring technologies, project types, and implementation patterns; -
suggesting professional titles that are specific but defensible; -
explaining why each title was selected; and - showing the limitations of
GitHub-based analysis.

## 3. Audience

DevIdentity is for **everyone who develops software**, including: -
students and beginners; - self-taught developers; - junior and mid-level
developers; - experienced developers and software engineers; and -
developers exploring or refining their professional positioning.

The product must not assume that public GitHub activity is a complete
record of someone's work. A person may have private repositories, work
in organizations, contribute outside GitHub, or have an inactive profile
despite substantial ability.

## 4. Product principles

1.  **Evidence before adjectives.** A title must be supported by
    collected evidence.
2.  **Personalized, not arbitrary.** Titles are dynamically generated;
    there is no fixed title catalogue.
3.  **Explainability.** Users can inspect the reasons and evidence
    behind each suggestion.
4.  **Honest confidence.** Confidence reflects evidence coverage and
    consistency, not how certain the model sounds.
5.  **No invented competence.** Repository signals are not proof of
    professional mastery.
6.  **Useful progress.** The interface communicates real analysis
    stages, not fabricated percentage progress.
7.  **Simple V1.** No accounts, database-backed history, social network,
    or payment system.
8.  **Respectful sharing.** Shared results contain only selected
    important information and are publicly viewable by anyone with the
    link until expiry.

## 5. V1 user journey

### 5.1 Enter a GitHub profile

The user may enter either: - a GitHub username; or - a GitHub profile
URL such as `https://github.com/octocat`.

The frontend should normalize valid input and provide immediate, helpful
correction guidance for malformed input. It must not claim that a
username exists based only on client-side syntax validation. The backend
verifies existence through GitHub.

The user is asked to analyze their own profile. V1 trusts this
declaration and does not implement GitHub OAuth ownership verification.

### 5.2 Submit one analysis request

The frontend sends one `POST /api/v1/analyses` request. The backend
validates the input independently and performs the analysis. The same
HTTP response streams progress events and, at the end, either the
complete result or a structured failure.

There is no separate start-job / poll-job workflow in V1.

### 5.3 Show progress

The interface displays clear stages corresponding to real backend
work: 1. validating the GitHub profile; 2. collecting public
repositories; 3. selecting up to 30 eligible repositories; 4. inspecting
repository metadata, README files, dependency manifests, and selected
source files; 5. extracting and consolidating evidence; 6. generating
identity suggestions with Gemini; 7. validating the suggestions; and 8.
preparing the result.

Progress indicators must be honest. Do not invent exact percentages
unless the backend can calculate them meaningfully. Use stage labels and
concise descriptions.

### 5.4 Insufficient evidence

If the backend determines that the profile does not provide enough
usable evidence, it returns an `INSUFFICIENT_DATA` outcome with an
explanation and a clear choice: - continue with a low-confidence result;
or - stop and return to the input.

The frontend must not silently generate authoritative-sounding titles
from inadequate evidence. If the user chooses to continue, the backend
proceeds with an explicit low-evidence flag and the result must visibly
communicate the limitation.

### 5.5 Reveal the result

The result page combines: - an engaging identity reveal; - one visually
prominent Best Match; - two Close Matches; - concise explanations; -
confidence labels; - expandable supporting evidence; - an analysis
summary; and - an expandable methodology explanation.

Exactly three suggestions are required for a successful result. The
result must not display fewer or more than three.

### 5.6 Regenerate

A user can request a fresh analysis using current public GitHub data. A
regeneration creates a new analysis and, if shared, a new share link. It
does not mutate a previously generated shared result.

### 5.7 Share

A user can create a public link to the important parts of a result.
Anyone who has the link can view it. The link expires seven days after
creation.

The shared view should contain only important information: - GitHub
username and profile link; - analysis date; - the three identity
suggestions; - their explanations and confidence; - concise supporting
evidence; and - a brief methodology/limitation note.

Do not include raw source-code excerpts, private information, API keys,
internal prompts, or unnecessary repository contents in a shared
payload.

## 6. Analysis scope

### 6.1 Repository eligibility

-   Analyze public repositories owned by the GitHub profile.
-   Exclude forks.
-   Include archived repositories.
-   Do not analyze private repositories.
-   Select a maximum of 30 repositories.
-   Prefer recent, substantial, informative projects rather than blindly
    taking the latest 30.

"Substantial" must be determined by transparent, explainable signals,
not commit count alone. Selection may consider: - recency of meaningful
activity; - repository description and README quality; - language and
topic metadata; - dependency manifests; - presence and structure of
source files; - evidence of an application, library, tool, or other
coherent project; - project completeness signals; and - diversity across
the user's work.

The selection algorithm must avoid treating stars, forks, or raw commit
volume as a direct measure of developer skill. Archived repositories
remain eligible because they may represent meaningful completed work.

### 6.2 Repository inspection

For each selected repository, inspect: - repository metadata: name,
description, URL, primary language, topics, timestamps, archive status
and other useful public metadata; - README content, within safe size
limits; - relevant dependency manifests, such as `package.json`,
`requirements.txt`, `pyproject.toml`, `Cargo.toml`, `go.mod`, `pom.xml`,
or equivalent files; and - selected source-code files chosen to provide
evidence of actual implementation patterns.

Do not download or send entire repositories to Gemini. Use bounded file
counts, file sizes, total bytes, and supported file types. Exclude
binaries, generated bundles, minified files, vendored dependencies,
lockfiles where they add no useful signal, secrets, and irrelevant
assets.

### 6.3 Evidence extraction

Before calling Gemini, the backend creates structured evidence, such
as: - languages and their evidence sources; - frameworks and libraries
found in manifests or source imports; - project types and application
patterns; - frontend, backend, API, database, mobile, AI/ML, automation,
infrastructure, or other observed patterns; - repository-level evidence
references; - activity and recency signals; and - limitations or missing
evidence.

Evidence must retain provenance: which repository and which metadata,
manifest, README, or selected source file supports it. Avoid claiming a
framework merely because a language is present.

## 7. Identity generation requirements

### 7.1 Dynamic titles

Titles are not restricted to fixed categories. Gemini may create
conventional or more distinctive professional titles, provided the
wording is: - professional; - understandable; - grounded in evidence; -
not inflated; and - useful for a portfolio, CV, or professional
introduction.

Examples only (not a fixed taxonomy): - Product-Minded Full-Stack
Developer - Backend Systems Developer - AI Application Developer -
Frontend Engineer - Software Automation Developer

### 7.2 Exactly three suggestions

The generated result must contain exactly: - one `BEST_MATCH`; - two
`CLOSE_MATCH` entries.

The two close matches should be meaningfully distinct from the best
match and from each other. They should not be near-duplicate
rephrasings.

### 7.3 Required fields per suggestion

Each suggestion includes: - stable ID within the result; -
`matchType`; - `title`; - concise explanation; - confidence level; -
evidence references; and - optionally a short limitation note where
relevant.

Confidence should use a small defined scale such as `HIGH`, `MEDIUM`,
and `LOW`, accompanied by a clear definition in the methodology. It must
not be presented as a scientifically calibrated probability unless
calibration work has been performed.

### 7.4 Validation and user retry

Gemini output is validated by the backend against a strict schema and
the evidence set. Unsupported evidence references, missing suggestions,
duplicate match types, malformed JSON, or unsupported claims cause the
response to be rejected.

**The system must not automatically retry Gemini.** If generation or
validation fails, the backend returns a friendly, retryable failure. The
frontend displays a **Try Again** button. Pressing it submits a new
analysis request. In the simplest V1 implementation, that new request
repeats the analysis pipeline; no hidden retry or server-side retained
job is assumed.

## 8. Visual and interaction direction

The experience should be both: - **engaging**, especially during the
identity reveal; and - **professional**, especially in the
evidence-backed report.

### Light Mode and Dark Mode

The web app must provide two complete appearance modes: - Light Mode; -
Dark Mode.

Users can switch between them using a visible theme toggle. Every page
and state must support both modes, including loading, progress, error,
insufficient-data, result, methodology, and shared-result views. Use
semantic design tokens so components do not hardcode colors
inconsistently. Respect the operating-system preference on first visit
if practical, while allowing the user to override it. Persistence may
use local storage; this is a UI preference, not a user account or server
database.

The phrase "light and dark" refers to **Light Mode and Dark Mode**, not
separate product themes or branding concepts.

### Responsive design

The app should work on mobile, tablet, and desktop. The primary analysis
flow and result cards must remain usable on narrow screens.

### Accessibility

Use semantic HTML, keyboard-accessible controls, visible focus states,
sufficient contrast in both modes, and accessible progress/error
announcements.

## 9. V1 scope

### Included

-   React + TypeScript + Vite frontend.
-   Tailwind CSS.
-   Express + TypeScript API.
-   pnpm workspaces monorepo.
-   Shared Zod contracts package.
-   GitHub public profile and repository analysis.
-   Maximum 30 selected repositories.
-   Exclude forks; include archived repositories.
-   Metadata, README, manifests, and selected source-code inspection.
-   Structured deterministic evidence extraction.
-   Google Gemini integration with configurable model.
-   Exactly three dynamic identities.
-   Strict output/evidence validation.
-   User-initiated retry after generation failure.
-   Insufficient-data decision flow.
-   Progress streaming in one request.
-   Public seven-day share links.
-   Regeneration with a new result and link.
-   Light Mode and Dark Mode.
-   Automated checks and deployment.

### Excluded

-   User accounts and authentication.
-   GitHub OAuth ownership verification.
-   Private repository analysis.
-   Database-backed history or saved analyses.
-   Social feed, comments, likes, or public user profiles.
-   Downloadable image cards.
-   Payments and subscriptions.
-   Organization/team analytics.
-   A claim that the result is an objective measurement of competence.

## 10. Success criteria

V1 is ready when: 1. A valid username or profile URL can be submitted.
2. Invalid input receives actionable guidance. 3. The backend analyzes
no more than 30 eligible repositories. 4. Forks are excluded and
archived repositories remain eligible. 5. Evidence is collected from the
agreed sources with bounded inspection. 6. Progress is streamed through
the original request. 7. A successful result contains exactly one Best
Match and two Close Matches. 8. Every suggestion has a defensible
explanation and evidence references. 9. Invalid AI output is rejected
without automatic retry and offers a user-triggered retry. 10.
Insufficient evidence is clearly disclosed and the user can choose
whether to continue. 11. A share link displays only the selected
important result data and is rejected after seven days by server-side
expiry validation. 12. Regeneration creates a new result and a new link.
13. Light Mode and Dark Mode work across all states. 14. CI checks run
on pull requests and deployment follows the agreed merge workflow. 15.
Both developers can independently run, test, and understand the project
using the documentation.

## 11. Non-goals and honest limitations

GitHub data is incomplete and can be misleading. A repository may be a
tutorial, school assignment, fork-derived project, collaboration,
experiment, or abandoned prototype. The system should phrase conclusions
as "your public GitHub work suggests..." rather than "you are
definitively...".

The analysis is an evidence-based positioning aid, not a hiring
assessment, certification, skill test, or guarantee of employment.
