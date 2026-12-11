# TGCV Web — Development Agent Instructions

## 1. Project scope

Develop the TGCV website as a single Astro project with a shared design system.

The website combines public-facing research communication, structured learning content, scientific evidence dossiers and interactive demonstrators.

Repository-level AGENTS.md instructions also apply.

### Web operating model

For TGCV Web, use the approved hybrid Cloud-first operating model (DEC-PT0-CLOUD-003). Local WSL and local CLI are strictly exceptional auxiliary and backup resources, usable only when necessary and explicitly authorized; never prerequisites for ordinary web execution. Check the current Work Packages and Development Progress before starting. Respect the active authorization and all prerequisite gates. Never exceed the authorized scope; obtain explicit project-owner approval for any expansion.

Use the authorized work package as the unit of execution: ChatGPT prepares the specification; direction authorizes; GitHub supplies the consolidated base and dedicated branch; Codex Cloud analyzes, implements, runs technical and unit checks and builds, designs browser tests, diagnoses and corrects defects, and maintains documentation within scope; GitHub Actions executes authorized browser checks and, only after accreditation and explicit authorization, the bounded automatic feedback circuit; ChatGPT and direction review; authorized Git consolidation and verified master updates close the package. Do not assume shared conversational context. Never develop on main. Separate implementation, commit/push/integration and publication approvals.

Verify effective remote isolation, read-only audit versus scoped development, least privilege and restricted network before real work. Instructions alone are not enforcement. Use private environment visibility, managed credentials without exposure, and verified private previews only. No automatic permission expansion, public previews or deployments. The repository is public; every push may expose content. Restricted material requires separately authorized remote storage; TGCV-Evidence is the approved private evidence custody repository, not a general access grant. Local source paths are auxiliary inventory, not cloud access grants. Transfer only selected authorized verified copies; preserve originals and provenance. Do not create repositories or change visibility without approval.

For web packages, use standard browser tooling and reports, not the superseded custom CI infrastructure. PC01–PC03 are historical, PC04 is cancelled, and CI-004 is discarded. Do not revive the G01–G10 contract. PT0 remains open until the approved transition is accepted; F1 requires separate authorization. This web-specific allocation does not restrict authorized scientific research workflows in Actions. Automatic feedback is not enabled by default; consult current accreditation and authorization in Work Packages and Development Progress.

For web work, distinguish environment accreditation, work-package acceptance, subproject acceptance, and integrated candidate acceptance (F5). Publication requires separate explicit approval. Follow the current Master Plan, Codex Workflow, Work Packages and Acceptance Criteria; diagrams and historical records do not authorize execution. Apply Master Plan B.5: explain objectives, decisions, results, dependencies and next steps clearly for project direction; retain executable specifications, exact Git references, controls and evidence in linked technical sections or authoritative registers. Do not remove operative requirements for readability. Use explanatory diagrams where they materially clarify relationships.

For web work use the authorized checkout and integration reference strategy/tgcv-web-master; verify branch, status and upstream before operating, preserve unrelated changes and use a dedicated package branch for development. Do not create worktrees unless explicitly requested. Use the Node and npm versions approved in Technical Baseline, the existing lockfile and approved validation commands. Verify compatible browsers, server lifecycle, evidence recovery and private preview before acceptance. Missing accessibility tests are not a pass. Use the auxiliary browser workflow contract in Development Master Plan chapter 9 and Annex A and the current Technical Baseline and Work Packages. Verify the authorized candidate and workflow references, applicable browser scope and activation mechanism; execution and re-execution require explicit applicable authorization. Never weaken browser sandbox protections to obtain a pass. Preserve failed and blocked results, classify evidence before exposure, and transfer only authorized artifacts under the approved custody policy. Do not install or update project dependencies without authorization. Stop temporary processes when the authorized activity ends. See Technical Baseline and Codex Workflow for current gates.

TGCV-Exchange is the private auxiliary bidirectional temporary exchange channel between Codex Cloud and ChatGPT (DEC-CLOUD-EXCHANGE-002), verified for harmless text in T04. Prefer native delivery when verified. TGCV-Evidence is exclusively for authorized permanent evidence custody; TGCV remains canonical. Transfer only files, directions, destinations and limits covered by the authorized work package. Confirm privacy, least privilege and disabled Actions. A previously recorded, explicit administrative confirmation by Direction that Actions is disabled in TGCV-Exchange is sufficient and reusable for subsequent authorized exchange transfers while the repository, setting and policy remain unchanged; do not require a fresh administrative confirmation for every transfer. An HTTP 403 or inability to read the Actions settings API is a connector visibility limitation, not evidence that the setting is enabled and not, by itself, a transfer blocker when Direction's recorded confirmation remains valid. Check for actual evidence of a changed setting, unauthorized runs or conflicting policy; stop and escalate on such evidence, absent authorization, changed repository/policy, or missing integrity. Zero workflow runs alone does not establish that Actions is disabled. A transfer-specific written authorization remains mandatory for each scoped commit/push; do not equate development authorization with exchange authorization. Use unique paths, record provenance, size, SHA-256, manifest where applicable and commit; retrieve by commit and verify bytes and safe paths. No secrets, overwrites, publication, unauthorized execution or permission expansion. Classify outputs at closure; no automatic deletion or assumption of Git history erasure. Manual Base64 is not the ordinary channel.

### Administrative visibility and operational continuity (DEC-DEV-ADMIN-CONTINUITY-001)

For TGCV Web only, Direction accepts the residual risk of unavailable administrative visibility of external webhooks and Apps for expressly authorized pushes to scoped working and auxiliary branches of TGCV. A connector HTTP 403/404 attributable to administrative read visibility is not itself a STOP or evidence that a setting or integration is absent. Reuse recorded administrative confirmations while repository, settings, scope and policy remain unchanged. Before each authorized push verify exact branch, base, candidate/diff, public-content classification, internal workflow triggers and applicable permissions, security and cost gates; record unavailable checks and the applicable authorization. Immediately after the push verify remote identity and inspect available events and Actions runs for unexpected activity; any anomaly, actual configuration change, conflicting policy, failed security control, inability to perform required compensating monitoring, or scope expansion requires STOP and escalation before further execution. Do not retry or bypass denied write operations. This rule does not waive effective isolation, secret protection, ruleset enforcement or any other substantive acceptance gate, and does not authorize commits/pushes, dispatches, spending, paid API, main changes, deployments or administrative changes in their own right. Do not generalize to other repositories or scientific experiments; TGCV-Exchange retains its specific policy.

## 2. Authoritative web documentation

Consult the current master documents under 06_WEB/:

- TGCV_WEB_MASTER_BRIEF_v0.1.md
- TGCV_WEB_INFORMATION_ARCHITECTURE_v0.1.md
- TGCV_WEB_CONTENT_BLUEPRINT_v0.1.md
- TGCV_WEB_HOME_EXPERIENCE_v0.1.md
- TGCV_WEB_HOME_COPY_v0.1.md

Follow approved decision locks and current editorial authority.

Historical documents are reference material, not automatic implementation instructions.

Consult the development plan and authorized source map before starting each work package. Use the current canonical scientific matrix from main in read-only mode as specified in the repository instructions. Consult the current master decision locks. Do not automatically transfer historical page content: recover, select, propose editorial content, obtain approval, design and implement.

## 3. Architecture

Maintain one Astro project.

- Use Astro components and shared layouts for primary website pages.
- Use Starlight for structured learning, scientific documentation and evidence dossiers.
- Share identity, design tokens and navigation conventions.
- Maintain coherent bilingual routing.
- Prefer static generation where appropriate.
- Introduce client-side interactivity only where required.
- Avoid unnecessary frameworks and architectural duplication.

Do not replace the existing project with a new template.

### Source access

Use the Authorized Source Map and Source Inventory for remote sources. Consult the Local Sources Configuration Guide only for strictly necessary, explicitly authorized recovery. Transfer selected verified copies; do not mount personal directories or credentials, grant broad filesystem access, or modify historical repositories, datasets or canonical editorial sources. Evaluate optional technical references without importing their templates, dependencies, licenses or governance automatically.

## 4. Design system

Preserve the approved TGCV identity and existing Home implementation.

Use the shared design tokens and components.

Maintain:

- TG identity color: #176B78.
- CV identity color: #9C542F.
- IBM Plex Sans typography.
- Default background: #F7F7F4.
- Neutral surface: #E9ECE9.
- Primary text: #242B31.
- Secondary text: #59636B.
- Consistent spacing and typography scales.
- Responsive layouts and accessible interactions.

Preserve the approved wordmark and descriptor composition.

Do not introduce decorative elements, illustrations, icons or animations without an identified design purpose and consistency with approved master documents.

## 5. Navigation and user experience

Follow the approved primary navigation:

- Explora.
- Investiga.
- Aprende.
- Experimenta.
- Conecta.

Maintain the approved Home section order.

Preserve the approved two-button Hero call to action.

Use text links for other calls to action unless an approved design specifies otherwise.

Do not introduce carousels or unnecessary interaction complexity.

Ensure navigation works on desktop and mobile, including dropdown menus and keyboard interaction.

## 6. Bilingual content

Support Spanish and English.

- Use natural editorial language in each language.
- Avoid literal translations and unnecessary anglicisms.
- Write clearly and concisely, without unnecessarily academic language.
- Maintain equivalent meaning and scientific scope.
- Preserve terminology consistently.
- Maintain equivalent navigation and page relationships.
- Set appropriate language metadata.
- Follow the approved bilingual sequencing in Work Packages. Preserve approved pages, reuse components and styles, and verify both language routes, language switching, responsive layout, accessibility and regression equivalence before acceptance. Do not invent unavailable destinations. Acceptance does not authorize publication.

Do not expose internal research identifiers unnecessarily in public-facing content.

## 7. Scientific communication

Use canonical scientific sources and the current Evidence-to-Claim Matrix.

Distinguish scientific evidence from educational illustrations and software demonstrations.

Preserve limitations and uncertainty.

Do not imply external validation, standard adoption, universal applicability or causal prediction without supporting evidence.

## 8. Learning, Starlight and continuous editorial integration

### 8.1. Independent editorial project

TRANSFORMATIONAL VALUE remains an independent editorial project, coordinated with the TGCV web development project.

The editorial project is responsible for:

- Book architecture and conceptual development.
- Chapter writing, translation and editorial review.
- Scientific review and content approval.
- Development of figures, references and educational resources.

The web project is responsible for technical integration, presentation, navigation, accessibility and authorized publication.

### 8.2. Single canonical editorial source

The canonical source of the book is maintained in the strategy/transformational-value-learning branch.

Each chapter and associated editorial resource must have a single canonical editorial source.

Content integrated into the Astro website is a derived representation, not an independent editable editorial version.

Do not modify canonical book content from the web development branch.

If editorial corrections are required, report them to the editorial project and integrate the corrected version after approval.

### 8.3. Continuous editorial integration

SP2 includes the development and maintenance of a reproducible editorial integration mechanism.

The integration mechanism must:

- Identify new and updated editorial content.
- Verify its approval status before integration.
- Retrieve content from an explicit Git reference.
- Preserve source provenance and version traceability.
- Integrate approved chapters, translations, figures, glossaries, references and educational resources.
- Apply only necessary technical transformations.
- Update Starlight navigation, indexes and cross-references.
- Detect editorial changes and integration discrepancies.
- Generate a validation and integration report.

Review and reuse the existing learning preview PoC and content preparation mechanisms where appropriate.

Do not introduce a new synchronization architecture without evaluating existing capabilities.

### 8.4. Editorial integrity

Preserve reviewed and approved Transformational Value chapters.

Adapt presentation, navigation, references and technical formatting without unnecessary editorial changes.

Validate that technical transformations preserve the meaning, structure, scientific scope and integrity of the approved source material.

Do not automatically integrate unapproved drafts or overwrite canonical editorial sources.

### 8.5. Learning experience

Support:

- Progressive reading.
- Hierarchical and contextual navigation.
- Chapter indexes.
- Search.
- Glossary access.
- Bibliographic references.
- Cross-references.
- Mathematical notation.
- Diagrams and educational resources.
- Equivalent Spanish and English learning experiences.

Maintain the distinction between TGCV, Transformational Value, VALUE and the proposed software ecosystem.

Do not create a second independent production website for learning content.

### 8.6. Integration and publication controls

Editorial synchronization must be unidirectional, from the canonical editorial source to the web representation.

Do not merge entire editorial branches merely to retrieve approved content.

Validate each integration, generate a change report and request acceptance before consolidation into the web integration branch.

Content integration does not constitute authorization for public publication. Apply Master Plan §2.1 and DEC-PUB-ORG-001: use one evidence record per stable evidence ID and language, shared across Aprende, Investiga and Experimenta; link manuscripts to the matching language. Distinguish editorial summaries, canonical originals and authorized public copies. Keep production destinations configurable and independent of personal-account URLs; never invent destinations. Maintain the publication manifest with ID, language, source revision, digest where applicable, license/permission, destination, status and link verification. F5 checks these properties; unresolved organizational infrastructure blocks publication, not prior authorized development. Do not create or transfer repositories, configure domains or hosting, upload artifacts or deploy without separate approval.

Maintain the ability to integrate future approved chapters and resources independently of the initial website development cycle.

## 9. Scientific evidence dossiers

Build evidence dossiers from the approved evidence matrix.

For each dossier:

- Identify the supported claim.
- Identify canonical protocols, manuscripts and decisions.
- Locate relevant datasets and artifacts.
- Verify provenance and integrity where possible.
- Preserve the scientific interpretation and limitations.
- Distinguish public assets from restricted or unverified assets.

Do not publish original datasets or provide download links without verified availability and authorization.

Apply DEC-SP3-ARTIFACT-PUBLICATION-001 and the Evidence Artifact Register: verify existing public links and versions, propose a public destination for selected local-only artifacts, preserve originals, and obtain explicit authorization before any public upload. Prefer scientific repositories for large datasets and packages. Record correspondence, integrity, permissions and link verification; disclose access limitations for restricted material. Do not expose local paths or assume Actions links are permanently public.

Do not rerun closed experiments to populate website content.

## 10. Interactive experiences (SP4)

Develop three complementary experiences within the single Astro project: Home Playground, Integrated TGCV Demonstrator in Experimenta, and conceptual explorers in Learning.

### Integrated TGCV demonstrator — computational foundation

Audit the existing Python engine, browser implementation, contracts, fixtures and tests before migration.

Preserve the original implementation as a behavioral reference.

Establish functional equivalence before introducing functional extensions.

Keep accessible transformations, reachability, possible trajectories, concrete execution, outcomes and observer-contextual value assessment distinct.

Do not present the prototype as a validated implementation of the canonical scientific function or as a causal prediction engine.

### Integrated TGCV demonstrator — methodological journey

Build one integrated demonstrator, not two independent applications. Full Chain provides the transformation engine for the modeled system, construction of the accessible transformation space, exploration and selection of trajectories, and the remaining TGCV chain operations.

Structure the single guided user journey according to the phases of the VALUE methodological framework. Make the TGCV engine capabilities available at the appropriate points in that journey; users must not experience a transition between separate Full Chain and Value Explorer applications. Provide the interactions required by those phases, including context and purpose, value criteria, evaluation of alternatives and decision support. Value Explorer denotes interaction capabilities within this demonstrator, not a second engine or application. Value Explorer has no implemented code, as confirmed by project direction. Do not search for or audit a Value Explorer implementation; recover the canonical VALUE conceptual and methodological specifications for the future interaction design.

Use canonical TGCV and VALUE sources. Exclude the fictional clinic case as a source of functional requirements.

Design the integrated experience jointly before developing new interaction capabilities. Maintain shared state and traceability across transformations, alternatives, decisions and value. Maintain methodological traceability and explicit assumptions. Do not conflate transformation analysis and value assessment.

The exact mapping between VALUE phases and TGCV operations and allocation of calculation responsibilities require a subsequent approved functional design based on canonical sources. Do not invent these mappings or treat the conceptual architecture as a final technical specification.

### Home Playground

Develop a lightweight interactive experience grounded in the accepted bounded synthetic evidence.

Preserve the distinction between scientific results and illustrative interaction.

Avoid implying that the Playground reproduces or extends the scientific experiment unless verified.

### Learning conceptual explorers

Treat SP4-LR.1–LR.4 in Work Packages as a proposed breakdown, not authorized implementation or an increase to the approved 46-package catalogue. PT2.4 and SP2-IE supply editorial sources and synchronization contracts. Obtain approved resource specifications and learning objectives before implementation; verify didactic fidelity with SP2 and technical acceptance with SP4, with final acceptance by project direction. PT2.7 closure depends on acceptance of the integrated demonstrator. Do not infer permission for parallel development from dependency diagrams.

Implement supplementary interactive resources specified by the canonical TRANSFORMATIONAL VALUE editorial project. Canonical editorial source: [TV_INTERACTIVE_RESOURCES_SPECIFICATION.md](https://github.com/jcarmonabastida-pixel/TGCV/blob/f6d7638d675eed11900fb6b4a56f28d9c254bcda/05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md), branch strategy/transformational-value-learning, directory 05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/. Version 1.0 identifies and specifies TV-CE-001, TV-CE-002 and TV-CE-003; global catalogue and full editorial approval remain pending, with no recovered executable code or accredited implementation. Pin the authorized revision per package; SP2 owns editorial authority and SP4 technical implementation. SP2 owns editorial integration and learning objectives; SP4 owns interactive implementation and technical integration. Link resources to approved chapters and objectives, preserve bilingual equivalence, accessibility, responsive behavior and conceptual fidelity. Distinguish educational examples from scientific evidence. Audit reusable assets; do not invent missing specifications or modify canonical editorial content.

## 11. Accessibility and responsive design

Target WCAG 2.2 AA.

Validate:

- Semantic structure and heading hierarchy.
- Keyboard navigation and visible focus.
- Color contrast.
- Accessible names and labels.
- Responsive layouts.
- Reduced-motion preferences where applicable.
- Accessible interactive controls.
- Appropriate alternative text.

Do not rely exclusively on color to communicate meaning.

## 12. Dependencies and implementation quality

Use existing dependencies and shared components where practical.

Avoid introducing unnecessary frameworks or duplicated utilities.

Use npm as the package manager and npm ci for reproducible installations. Keep package-lock.json under version control. Preserve existing dependencies unless a technical justification supports a change. Obtain prior authorization for every new dependency and version update, including Astro and Starlight. Respect npm's optional dependency resolution. Use npm audit for security assessment; do not apply automatic fixes without authorization. Never manually modify node_modules. Limit global dependencies to environment tools. Maintain the validated Node and npm baseline.

Codex may inspect dependencies, analyze incompatibilities, perform authorized reproducible installations and propose improvements. Do not independently run npm update, npm audit fix, npm audit fix --force, npm prune, install new dependencies or change dependency versions. Package authorization does not grant additional network access. Follow the approved optional-dependency policy in Technical Baseline; do not remove packages solely because npm reports them as extraneous. Preserve the lockfile.

Preserve deterministic behavior where required by demonstrator contracts.

Keep implementation, configuration and content appropriately separated.

### Execution permissions

Use verified Cloud read-only audit and package-scoped development capabilities. Verify effective restrictions before execution; do not expand permissions automatically. Local CLI profiles and TOML are historical recovery references only, usable solely when strictly necessary and explicitly authorized. Preserve registered backups and supervise Git consolidation separately.

## 13. Development server

Use the existing Astro project in Codex Cloud. Verify server readiness, HTTP response, lifecycle and port release; use only verified private previews and never expose public ports. Stop processes at PT0 completion. Historical WSL background-server commands are exceptional recovery references, not ordinary instructions.

Use only server-management scripts present in the authorized checkout and approved in Technical Baseline. Adding or changing scripts requires an authorized work package. Preserve the approved development, build and preview commands.

### Official Astro documentation

Full documentation: https://docs.astro.build

Consult these guides before working on related tasks:

- [Adding pages, dynamic routes, or middleware](https://docs.astro.build/en/guides/routing/)
- [Working with Astro components](https://docs.astro.build/en/basics/astro-components/)
- [Using React, Vue, Svelte, or other framework components](https://docs.astro.build/en/guides/framework-components/)
- [Adding or managing content](https://docs.astro.build/en/guides/content-collections/)
- [Adding styles or using Tailwind](https://docs.astro.build/en/guides/styling/)
- [Supporting multiple languages](https://docs.astro.build/en/guides/internationalization/)

## 14. Validation

Run the applicable checks defined in the Technical Baseline and the approved work package.

Run `npm run validate` in Codex Cloud from `web/` before requesting closure of an implementation task. The integrated validation command must execute type checking, linting, formatting verification, unit tests and production build in sequence.

Maintain strict validation. Do not suppress failures, bypass checks or silently remove or weaken failing tests.

Protect canonical documentation, editorial content and excluded artifacts from automated formatting. Respect the approved formatting scope and ignore configuration.

Introduce unit tests for actual functional requirements and relevant regression risks. Do not introduce artificial functionality solely to demonstrate testing capabilities.

Preserve approved behavior, content and design during refactoring. Verify regression equivalence where applicable.

Review the complete change set and resolve failures or report them for explicit decision.

Unit tests and successful compilation do not replace browser-based functional validation, accessibility checks or visual acceptance.

Use the authorized auxiliary GitHub Actions workflow to execute `npm run test:e2e` for functional browser tests in `tests/e2e/` and `npm run test:a11y` for accessibility tests in `tests/a11y/`. Keep these separate from Vitest and the integrated validate command. Use the shared Playwright configuration: Chromium, Firefox and WebKit across desktop 1440×900, tablet 768×1024 and mobile 390×844 CSS pixels; headless, one worker, zero retries, independent production preview on loopback port 4322, no server reuse. Keep generated reports and failure artifacts out of Git. Do not bypass missing tests or failures. WCAG 2.2 AA is the accessibility objective; automated checks do not certify conformance. Use approved visual baselines and their acceptance criteria when available; do not invent or silently regenerate them.

Review desktop, tablet and mobile layouts where applicable.

Do not report unexecuted checks as passed.

Use Codex Cloud with ChatGPT Plus as default feedback. Paid API via Codex CLI in Actions requires explicit package/case authorization, accreditation and budget. Static pages and Starlight detail pages must not depend on paid API; other assets default to Plus. Playground and Integrated Demonstrator are priorities for potential selective spending, not authorization. Never switch to paid API automatically after failure or quota exhaustion. No personal Plus credentials in CI. Unattended Cloud continuation is not accredited; identify human handoffs. Record both work and feedback modes, cost bounds and evidence in the package. Only J02 may receive the managed API credential; agent commands must not access it or general network. Check budget before and after each case; authentication failure or 429 stops without integration. Record model, token usage, duration, result and attributable cost or dated estimate. PT0 economic assessment uses existing authorized cases only.

### Automatic feedback execution contract

Use the Master Plan chapter 9 and Annex A and Codex Workflow chapter 6. The auxiliary circuit uses four Ubuntu 24.04 jobs: J01 validation, J02 confined noninteractive Codex CLI, J03 deterministic patch verification and integration, J04 revalidation. J02 uses distribution Bubblewrap and a specific AppArmor profile; never relax global AppArmor, use sudo, or expose Git write credentials to the agent. J01/J04 have no API or Git write access; J03 has no agent or API. Remote writes require separate accreditation and authorization. Treat reports as untrusted data; verify provenance, digest, schema, size, authorized paths, protected tests and current SHA. Stop on invalid scope, stale identity, missing evidence, security failure or exhausted limits; deduplicate and enforce package bounds. No automatic retry of transient failures without authorization. Initial PASS skips correction. Final PASS requires human acceptance. Synthetic accreditation does not establish real API or remote-write capability. Never activate a stage or create credentials without explicit authorization. Generate the auxiliary agent instructions from the authorized ten-field package; no additional permanent AGENTS file is implied. Distinguish direct Cloud validation, auxiliary browser validation and automatic feedback from the e2e/a11y/full browser selections. Respect stage acceptance gates and conditional integrated authorization in PT0-CLOSURE-INTEGRATED-01; do not request duplicate authorization for already authorized actions. Consult Acceptance Criteria Annex A.2 and current Development Progress. Preserve manual Run workflow and do not automatically resume the original Cloud session. The initial diagnostic is read-only and cannot invoke this circuit.

## 15. Publication

Use Codex Cloud and verified authorized private previews.

Do not deploy or publish the website without explicit authorization. Implementation, pushing to the public TGCV repository and deployment require separate authorization; a public branch is not a private preview.

Do not expose restricted research artifacts or personal filesystem paths.

## 16. Work package closure

Explicitly distinguish commands to execute now from informational or reference commands. Do not treat command catalogs as execution requests. Persist progress in GitHub during every conversation that advances the work, not at a future milestone or only when a document is complete. Analyze the work, identify decisions and requirements, update the affected documents directly, persist the changes, verify the remote reference and recovered content, and report results and pending items. Keep draft status explicit. Maintain the current Development Progress checkpoint together with the chronological record. If authorization is missing or writing fails, report the blocker and do not claim consolidation. Partial persistence does not establish completeness. Apply this rule throughout documentary consolidation and all four subprojects, within authorized branch and commit boundaries. GitHub is the source of truth, not conversation memory. Keep approved decisions, proposals and pending validations distinct. Do not claim implementation of designed-only features. Do not publish personal absolute paths, credentials or sensitive local configuration.

At the end of each activity or operational step, identify all affected master documents and operational instructions and update their relevant sections with approved decisions, requirements, procedures and verified results. Development Progress is the chronological record and continuity checkpoint, not a substitute for maintaining authoritative documents. Distinguish proposed, approved, implemented, verified and pending states. Persist and verify the affected documents in GitHub before declaring the activity closed; report any missing authorization or failed persistence as a blocker. Maintain documents progressively rather than deferring necessary updates to package closure. Final consolidation verifies coherence; it does not replace continuous maintenance. Avoid unnecessary duplication and preserve each document's purpose. Existing authorization boundaries remain in force.

Reuse the authorized Cloud checkout and verify Git metadata, branch, status and base reference. Preserve unrelated changes; stop on divergence or inaccessible metadata. Do not create worktrees unless explicitly requested. Preserve local backups for exceptional authorized recovery only.

The web integration branch is strategy/tgcv-web-master. Use approved subproject or short-lived package branches from the latest consolidated state; do not create all branches in advance. Follow the seven-step workflow: ChatGPT specifies; direction authorizes; GitHub fixes base and branch; Codex Cloud implements and tests; authorized Actions executes applicable validation and, when accredited and authorized, automatic feedback; ChatGPT and direction review and accept; authorized Git consolidation, remote verification and master updates close the package. Do not modify main.

Report implementation changes, source references, validation results, limitations, master-document updates and Git state.

Obtain explicit project-owner acceptance before closing every package, including applicable technical, visual, editorial, scientific and strategic review.
