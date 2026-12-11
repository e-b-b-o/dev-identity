# DevIdentity project handoff

This package contains the agreed V1 planning documents for Ebba and Eyu.

-   `PROJECT-VISION.md` --- product scope and user experience.
-   `TECHNICAL-AGREEMENT.md` --- architecture, security, engineering and
    collaboration rules.
-   `API-CONTRACT.md` --- frontend/backend interface and streaming
    protocol.
-   `TASK-ROADMAP.md` --- ordered tasks, owners, reviewers and
    acceptance criteria.

## Important decisions to resolve before implementation

1.  Choose the insufficient-evidence interaction protocol in
    `API-CONTRACT.md` Section 5 and update the technical agreement.
2.  Verify GitHub token permissions and current Gemini model/API details
    during implementation.
3.  Test SSE streaming on the actual Render deployment before committing
    to production.
4.  Set and securely store the share-token signing secret.
5.  Agree on task estimates and create GitHub Issues from
    `TASK-ROADMAP.md`.

These documents are the V1 baseline. Changes to product scope, API
behavior, or engineering standards should be agreed by both partners and
reflected in the documents.
