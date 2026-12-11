# DevIdentity --- Task Roadmap

**Version:** 1.0\
**Partners:** Ebba and Eyu\
**Assignment model:** One owner, one peer reviewer\
**Workflow:** Issue → branch → implementation/tests → PR → peer review →
merge

------------------------------------------------------------------------

## 1. How to use this roadmap

Every task should become a GitHub Issue. The owner implements it; the
other partner reviews the PR. Both developers may work across frontend
and backend. Assignments below are an initial balanced proposal, not
permanent specialization.

-   **Ebba** is project coordinator and owns delivery coordination.
-   **Eyu** has equal ownership and equal decision-making input.
-   Both own 50% of the project.
-   Every PR requires the other partner's approval.
-   Do not merge directly to `main`.
-   Do not start a dependent task until its prerequisites are merged or
    the contract is agreed.
-   If actual effort is unbalanced, rebalance future tasks.

### Branch naming

Use: - `feat/<issue-id>-short-description` -
`fix/<issue-id>-short-description` -
`docs/<issue-id>-short-description` -
`test/<issue-id>-short-description` -
`chore/<issue-id>-short-description`

Examples: - `docs/01-project-docs` -
`feat/08-analysis-stream-contract` -
`feat/17-github-repository-selector`

### PR expectations

Every PR includes: - purpose and summary; - linked Issue; - key
implementation decisions; - tests run and results; - screenshots for UI
changes; - API/contract impact; - known limitations; and - reviewer
instructions.

## 2. Phase 0 --- Agreement and repository foundation

  --------------------------------------------------------------------------
  ID           Task                   Owner        Reviewer     Depends on
  ------------ ---------------------- ------------ ------------ ------------
  T01          Review and approve     Ebba         Eyu          ---
               product vision                                   

  T02          Review and approve     Eyu          Ebba         T01
               technical agreement                              

  T03          Review and approve API Ebba         Eyu          T01, T02
               contract, including                              
               insufficient-data                                
               protocol choice                                  

  T04          Create GitHub          Ebba         Eyu          T01
               repository and protect                           
               `main`                                           

  T05          Initialize pnpm        Eyu          Ebba         T04
               workspace and root                               
               scripts                                          

  T06          Scaffold React/Vite    Ebba         Eyu          T05
               web app and Express                              
               API app                                          

  T07          Create shared          Eyu          Ebba         T05
               `packages/contracts`                             
               package with Zod                                 

  T08          Configure formatting,  Ebba         Eyu          T06, T07
               linting, TypeScript                              
               and test tooling                                 

  T09          Add GitHub Actions PR  Eyu          Ebba         T08
               checks                                           

  T10          Add `.env.example`,    Ebba         Eyu          T06
               environment validation                           
               and README setup guide                           
  --------------------------------------------------------------------------

**Acceptance criteria** - Both developers can clone, install, run, test,
and build the monorepo. - Workspace scripts run from the repository
root. - `web`, `api`, and `contracts` resolve each other correctly. - No
secrets are committed. - CI runs lint, type-check, tests, and builds on
pull requests. - `main` requires PR review and passing checks.

## 3. Phase 1 --- Shared contract and application foundations

  --------------------------------------------------------------------------
  ID           Task                   Owner        Reviewer     Depends on
  ------------ ---------------------- ------------ ------------ ------------
  T11          Implement common API   Eyu          Ebba         T07, T03
               error and request ID                             
               schemas                                          

  T12          Implement analysis     Ebba         Eyu          T07, T03
               request/result/event                             
               Zod schemas                                      

  T13          Implement share        Eyu          Ebba         T07, T03
               request/result schemas                           

  T14          Create Express app,    Ebba         Eyu          T11
               middleware, CORS,                                
               request IDs and error                            
               handler                                          

  T15          Create health endpoint Eyu          Ebba         T14
               and API smoke test                               

  T16          Create React app       Eyu          Ebba         T06
               shell, routing and                               
               global layout                                    

  T17          Create design tokens   Ebba         Eyu          T16
               and Light Mode/Dark                              
               Mode toggle                                      

  T18          Create shared UI       Eyu          Ebba         T17
               primitives and                                   
               responsive layout                                
               foundations                                      
  --------------------------------------------------------------------------

**Acceptance criteria** - Frontend and backend import shared types from
`packages/contracts`. - Unknown/invalid request bodies return consistent
errors. - API has request IDs and safe error handling. - Light and dark
appearance work on the app shell and all shared primitives. - No
duplicate request/response TypeScript interfaces are maintained in each
app.

## 4. Phase 2 --- GitHub profile and repository collection

  --------------------------------------------------------------------------
  ID            Task               Owner         Reviewer      Depends on
  ------------- ------------------ ------------- ------------- -------------
  T19           Build GitHub       Ebba          Eyu           T12
                username/profile                               
                URL normalization                              
                utility                                        

  T20           Build frontend     Eyu           Ebba          T19
                GitHub input and                               
                field validation                               

  T21           Implement secure   Eyu           Ebba          T10, T14
                GitHub API client                              
                with backend token                             

  T22           Retrieve public    Ebba          Eyu           T21
                profile and                                    
                paginate public                                
                repositories                                   

  T23           Filter forks while Eyu           Ebba          T22
                retaining archived                             
                repositories                                   

  T24           Implement          Ebba          Eyu           T23
                repository ranking                             
                and maximum-30                                 
                selector                                       

  T25           Implement bounded  Eyu           Ebba          T24
                README, manifest                               
                and                                            
                selected-source                                
                inspection                                     

  T26           Add GitHub         Ebba          Eyu           T21, T25
                rate-limit,                                    
                timeout and                                    
                upstream error                                 
                handling                                       
  --------------------------------------------------------------------------

**Acceptance criteria** - Username and supported profile URL forms
normalize consistently. - Backend independently validates the
username. - Only public owned repositories are eligible. - Forks are
excluded; archived repositories are not excluded solely for being
archived. - At most 30 repositories are selected. - Selection is
deterministic for the same input snapshot and documented signals. - File
inspection enforces size/type/count/time limits. - No GitHub token
reaches the browser or logs.

## 5. Phase 3 --- Evidence extraction and quality policy

  ----------------------------------------------------------------------------
  ID           Task                     Owner        Reviewer     Depends on
  ------------ ------------------------ ------------ ------------ ------------
  T27          Define evidence data     Ebba         Eyu          T12, T25
               model and provenance                               
               references                                         

  T28          Extract language,        Eyu          Ebba         T27
               framework and dependency                           
               evidence                                           

  T29          Extract project-type and Ebba         Eyu          T27
               implementation-pattern                             
               evidence                                           

  T30          Implement evidence       Eyu          Ebba         T28, T29
               consolidation and                                  
               duplicate reduction                                

  T31          Define and implement     Ebba         Eyu          T30
               insufficient-evidence                              
               threshold                                          

  T32          Build repository         Eyu          Ebba         T24, T30,
               selection/evidence                                 T31
               fixture tests                                      
  ----------------------------------------------------------------------------

**Acceptance criteria** - Every evidence item has a stable ID and source
provenance. - Framework claims have direct evidence, not language-only
inference. - Duplicate evidence is consolidated. - Thresholds are
documented and testable. - Insufficient data is communicated without
making unsupported identities sound authoritative.

## 6. Phase 4 --- Gemini and identity validation

  -----------------------------------------------------------------------
  ID           Task                Owner        Reviewer     Depends on
  ------------ ------------------- ------------ ------------ ------------
  T33          Implement           Ebba         Eyu          T10
               configurable Gemini                           
               provider adapter                              

  T34          Design structured   Eyu          Ebba         T27, T33
               prompt and                                    
               constrained JSON                              
               output                                        

  T35          Implement strict    Ebba         Eyu          T12, T34
               three-suggestion                              
               schema validation                             

  T36          Validate evidence   Eyu          Ebba         T30, T35
               references and                                
               reject unsupported                            
               references/claims                             

  T37          Implement AI        Ebba         Eyu          T35, T36
               failure                                       
               normalization and                             
               user-triggered                                
               retry semantics                               

  T38          Add mocked Gemini   Eyu          Ebba         T33--T37
               fixtures and                                  
               invalid-output                                
               tests                                         
  -----------------------------------------------------------------------

**Acceptance criteria** - Gemini receives structured evidence, not
entire repositories. - Model name is configurable through environment. -
Successful output contains exactly one Best Match and two Close
Matches. - Titles are distinct and dynamically generated. - All evidence
IDs resolve to evidence from the analysis. - Invalid output is
rejected. - No automatic Gemini retry occurs. - Retry is initiated only
by a new user action.

## 7. Phase 5 --- Streaming orchestration and frontend analysis experience

  ------------------------------------------------------------------------
  ID           Task                 Owner        Reviewer     Depends on
  ------------ -------------------- ------------ ------------ ------------
  T39          Implement analysis   Eyu          Ebba         T21--T38
               orchestration                                  
               service                                        

  T40          Implement POST       Ebba         Eyu          T39, T12
               `/api/v1/analyses`                             
               SSE response                                   

  T41          Implement            Eyu          Ebba         T40
               incremental SSE                                
               parser for POST                                
               fetch stream                                   

  T42          Build analysis       Ebba         Eyu          T41
               progress UI and real                           
               stage mapping                                  

  T43          Connect input form   Eyu          Ebba         T20, T41,
               to analysis stream                             T42
               and terminal states                            

  T44          Implement            Ebba         Eyu          T31, T40
               insufficient-data                              
               user decision flow                             

  T45          Implement terminal   Eyu          Ebba         T37, T43
               error display and                              
               Try Again action                               

  T46          Add cancellation,    Ebba         Eyu          T40--T45
               disconnect and                                 
               stream interruption                            
               handling                                       
  ------------------------------------------------------------------------

**Acceptance criteria** - One normal submit action creates one analysis
request. - Progress is streamed from real backend stages. - The parser
handles events split across chunks and multiple events in a chunk. - The
UI does not treat HTTP 200 alone as completion. - A terminal event is
required. - Retry button sends a new request; server does not silently
retry Gemini. - Insufficient-data behavior matches the mutually selected
API protocol. - User can cancel/leave without leaking server resources.

## 8. Phase 6 --- Results and methodology experience

  -----------------------------------------------------------------------
  ID            Task            Owner         Reviewer      Depends on
  ------------- --------------- ------------- ------------- -------------
  T47           Build Best      Eyu           Ebba          T12, T43
                Match result                                
                presentation                                

  T48           Build Close     Ebba          Eyu           T47
                Match cards and                             
                responsive                                  
                result layout                               

  T49           Build           Eyu           Ebba          T47
                expandable                                  
                evidence view                               

  T50           Build analysis  Ebba          Eyu           T22--T30
                summary and                                 
                repository                                  
                statistics                                  

  T51           Build           Eyu           Ebba          T01, T31
                expandable                                  
                methodology and                             
                limitations                                 
                section                                     

  T52           Add             Ebba          Eyu           T43, T47
                regeneration                                
                flow and                                    
                generated-at                                
                timestamp                                   

  T53           Accessibility   Eyu           Ebba          T47--T52
                and Light/Dark                              
                Mode review for                             
                all states                                  
  -----------------------------------------------------------------------

**Acceptance criteria** - Exactly three identities are rendered in
correct order. - Best Match is visually clear without overstating
confidence. - Evidence can be expanded and traced to repository/source
kind. - Summary counts are consistent. - Methodology and limitations are
discoverable. - Regeneration creates a fresh analysis. - Every state is
responsive and supports both appearance modes.

## 9. Phase 7 --- Public seven-day sharing

  -----------------------------------------------------------------------------
  ID           Task                      Owner        Reviewer     Depends on
  ------------ ------------------------- ------------ ------------ ------------
  T54          Define compact share-safe Ebba         Eyu          T12, T47
               result projection and                               
               size budget                                         

  T55          Implement signed          Eyu          Ebba         T13, T54
               stateless token creation                            
               and verification                                    

  T56          Implement POST            Ebba         Eyu          T55
               `/api/v1/shares`                                    

  T57          Implement GET             Eyu          Ebba         T55
               `/api/v1/shares/:token`                             

  T58          Build public share page   Ebba         Eyu          T57
               and expired/invalid                                 
               states                                              

  T59          Add public-sharing        Eyu          Ebba         T56, T58
               warning, copy-link action                           
               and expiry display                                  

  T60          Test tampering, expiry,   Ebba         Eyu          T55--T59
               size limits and token                               
               versioning                                          
  -----------------------------------------------------------------------------

**Acceptance criteria** - Shared payload contains only important
approved fields. - Analysis result signature is issued by the backend
and verified before share creation. - Public share token is signed and
verified on the backend. - Expiry is seven days after issuance and
enforced server-side. - Tampered and expired links are rejected. - Share
URL is public to anyone who has it. - No database is used. - Oversized
result is rejected with a clear message. - Regeneration creates a new
result and new share link. - Previous link remains valid until its own
expiry.

## 10. Phase 8 --- Hardening, deployment and release

  -------------------------------------------------------------------------
  ID            Task              Owner         Reviewer      Depends on
  ------------- ----------------- ------------- ------------- -------------
  T61           Add frontend      Eyu           Ebba          T43--T53
                form, stream and                              
                result tests                                  

  T62           Add backend       Ebba          Eyu           T39--T60
                integration and                               
                failure-path                                  
                tests                                         

  T63           Add end-to-end    Eyu           Ebba          T61, T62
                critical-flow                                 
                smoke test                                    

  T64           Configure Vercel  Ebba          Eyu           T09, T63
                frontend                                      
                deployment                                    

  T65           Configure Render  Eyu           Ebba          T09, T63
                API deployment                                
                and secrets                                   

  T66           Verify production Ebba          Eyu           T64, T65
                CORS, streaming,                              
                timeout and                                   
                buffering                                     
                behavior                                      

  T67           Add               Eyu           Ebba          T65
                monitoring-safe                               
                logs and                                      
                production error                              
                diagnostics                                   

  T68           Complete README,  Ebba          Eyu           T64--T67
                setup guide and                               
                release checklist                             

  T69           Final acceptance  Both          Both          T68
                review and V1                                 
                release                                       
  -------------------------------------------------------------------------

**Acceptance criteria** - Critical user journey works against deployed
services. - Production stream is not buffered or prematurely timed
out. - Required secrets are configured only on the backend. - CORS
permits only intended origins. - Production error responses are safe. -
Both developers can deploy, debug, and maintain the app. - Both partners
approve V1 release.

## 11. Workload balancing

The task list intentionally alternates ownership and gives both partners
meaningful work across frontend, backend, contracts, testing, and
deployment.

Do not use task count as the sole measure of fairness. Before starting a
phase, review estimated effort together. If one task is substantially
larger, split it into smaller issues or rebalance upcoming tasks.

For each issue, add: - priority; - estimate (small/medium/large, or
agreed points); - owner; - reviewer; - dependencies; - acceptance
criteria; - test expectations; and - relevant contract/document links.

## 12. Suggested GitHub Project columns

1.  **Backlog**
2.  **Ready**
3.  **In Progress**
4.  **In Review**
5.  **Changes Requested**
6.  **Done**
7.  **Blocked**

Only move an issue to Done after its PR is approved, required checks
pass, and it is merged.

## 13. First five tasks to start with

1.  T01 --- Review and approve product vision.
2.  T02 --- Review and approve technical agreement.
3.  T03 --- Review and approve API contract, including the
    insufficient-data protocol choice.
4.  T04 --- Create repository and protect `main`.
5.  T05 --- Initialize pnpm workspace.

Do not start independent frontend and backend feature implementation
until the API contract and shared contracts package are agreed.

------------------------------------------------------------------------

## Appendix --- Task assignment principle

Assignments are initial recommendations. Ebba and Eyu may swap an
owner/reviewer pair before starting a task if both agree. Once work
begins, avoid changing ownership casually because it creates context
loss. The reviewer should challenge correctness, maintainability,
security, tests, and contract compliance --- not merely approve
formatting.
