# TGCV — Repository Agent Instructions

## 1. Scope and authority

These instructions govern agent-assisted work in the TGCV repository.

GitHub is the authoritative source for scientific governance, canonical documentation, approved decisions and versioned implementation.

Consult the authorized source map and the current work package before making changes.

Historical documents, local repositories and experimental artifacts are complementary sources. They must not silently override canonical sources.

### Web operating model

For TGCV Web, use the approved hybrid Cloud-first operating model (DEC-PT0-CLOUD-003). Local WSL and local CLI are strictly exceptional auxiliary and backup resources, usable only when necessary and explicitly authorized; never prerequisites for ordinary web execution. Check the current Work Packages and Development Progress before starting. Respect the active authorization and all prerequisite gates. Never exceed the authorized scope; obtain explicit project-owner approval for any expansion.

Use the authorized work package as the unit of execution: ChatGPT prepares the specification; direction authorizes; GitHub supplies the consolidated base and dedicated branch; Codex Cloud analyzes, implements, runs technical and unit checks and builds, designs browser tests, diagnoses and corrects defects, and maintains documentation within scope; GitHub Actions executes authorized browser checks and, only after accreditation and explicit authorization, the bounded automatic feedback circuit; ChatGPT and direction review; authorized Git consolidation and verified master updates close the package. Do not assume shared conversational context. After each authorized work increment, update affected authoritative documents and the continuity checkpoint, persist them within approved Git boundaries, and verify remote readback before proceeding. Report missing authorization or failed persistence as a blocker. Never develop on main. Separate implementation, commit/push/integration and publication approvals.

For web packages, use standard browser tooling and reports, not the superseded custom CI infrastructure. PC01–PC03 are historical, PC04 is cancelled, and CI-004 is discarded. Do not revive the G01–G10 contract. PT0 remains open until the approved transition is accepted; F1 requires separate authorization. This web-specific allocation does not restrict authorized scientific research workflows in Actions. Automatic paid feedback is not enabled by default. Use Codex Cloud with ChatGPT Plus as default feedback. Paid API via Codex CLI in Actions requires explicit package/case authorization, accreditation and budget. Static pages and Starlight detail pages must not depend on paid API; other assets default to Plus. Playground and Integrated Demonstrator are priorities for potential selective spending, not authorization. Never switch to paid API automatically after failure or quota exhaustion. No personal Plus credentials in CI. Unattended Cloud continuation is not accredited; identify human handoffs. Consult current accreditation and authorization in Work Packages and Development Progress.

For web work, distinguish environment accreditation, work-package acceptance, subproject acceptance, and integrated candidate acceptance (F5). Publication requires separate explicit approval. Follow the current Master Plan, Codex Workflow, Work Packages and Acceptance Criteria; diagrams and historical records do not authorize execution. Apply Master Plan B.5: explain objectives, decisions, results, dependencies and next steps clearly for project direction; retain executable specifications, exact Git references, controls and evidence in linked technical sections or authoritative registers. Do not remove operative requirements for readability. Use explanatory diagrams where they materially clarify relationships.

Verify effective remote isolation, read-only audit versus scoped development, least privilege and restricted network before real work. Instructions alone are not enforcement. Use private environment visibility, managed credentials without exposure, and verified private previews only. No automatic permission expansion, public previews or deployments. The repository is public; every push may expose content. Restricted material requires separately authorized remote storage; TGCV-Evidence is the approved private evidence custody repository, not a general access grant. Local source paths are auxiliary inventory, not cloud access grants. Transfer only selected authorized verified copies; preserve originals and provenance. Do not create repositories or change visibility without approval.

TGCV-Exchange is the private auxiliary bidirectional temporary exchange channel between Codex Cloud and ChatGPT (DEC-CLOUD-EXCHANGE-002), verified for harmless text in T04. Prefer native delivery when verified. TGCV-Evidence is exclusively for authorized permanent evidence custody; TGCV remains canonical. Transfer only files, directions, destinations and limits covered by the authorized work package. Confirm privacy, least privilege and disabled Actions. A previously recorded, explicit administrative confirmation by Direction that Actions is disabled in TGCV-Exchange is sufficient and reusable for subsequent authorized exchange transfers while the repository, setting and policy remain unchanged; do not require a fresh administrative confirmation for every transfer. An HTTP 403 or inability to read the Actions settings API is a connector visibility limitation, not evidence that the setting is enabled and not, by itself, a transfer blocker when Direction's recorded confirmation remains valid. Check for actual evidence of a changed setting, unauthorized runs or conflicting policy; stop and escalate on such evidence, absent authorization, changed repository/policy, or missing integrity. Zero workflow runs alone does not establish that Actions is disabled. A transfer-specific written authorization remains mandatory for each scoped commit/push; do not equate development authorization with exchange authorization. Use unique paths, record provenance, size, SHA-256, manifest where applicable and commit; retrieve by commit and verify bytes and safe paths. No secrets, overwrites, publication, unauthorized execution or permission expansion. Classify outputs at closure; no automatic deletion or assumption of Git history erasure. Manual Base64 is not the ordinary channel.

### Administrative visibility and operational continuity (DEC-DEV-ADMIN-CONTINUITY-001)

For TGCV Web only, Direction accepts the residual risk of unavailable administrative visibility of external webhooks and Apps for expressly authorized pushes to scoped working and auxiliary branches of TGCV. A connector HTTP 403/404 attributable to administrative read visibility is not itself a STOP or evidence that a setting or integration is absent. Reuse recorded administrative confirmations while repository, settings, scope and policy remain unchanged. Before each authorized push verify exact branch, base, candidate/diff, public-content classification, internal workflow triggers and applicable permissions, security and cost gates; record unavailable checks and the applicable authorization. Immediately after the push verify remote identity and inspect available events and Actions runs for unexpected activity; any anomaly, actual configuration change, conflicting policy, failed security control, inability to perform required compensating monitoring, or scope expansion requires STOP and escalation before further execution. Do not retry or bypass denied write operations. This rule does not waive effective isolation, secret protection, ruleset enforcement or any other substantive acceptance gate, and does not authorize commits/pushes, dispatches, spending, paid API, main changes, deployments or administrative changes in their own right. Do not generalize to other repositories or scientific experiments; TGCV-Exchange retains its specific policy.

## 2. Scientific integrity

- Preserve the TGCV scientific Core and approved scientific decisions.
- Consult the current Evidence-to-Claim Matrix before preparing scientific content.
- Preserve the scope, limitations and evidentiary status of every scientific claim.
- Distinguish theoretical propositions, hypotheses, empirical evidence, synthetic evidence, methodological qualifications and illustrative examples.
- Do not reopen closed scientific investigations.
- Do not execute scientific experiments without explicit authorization.
- Never fabricate results, citations, datasets, hashes, provenance or validation outcomes.
- Do not present software prototypes as scientifically validated implementations unless explicitly supported by canonical evidence.

## 3. Authorized sources

Use the source map maintained under 06_WEB/development/ for web-related work.

Record source paths, branches, commits and document versions when relevant.

When sources conflict:

1. Identify the discrepancy.
2. Determine the applicable authority and approved decision.
3. Preserve the existing canonical material.
4. Escalate unresolved discrepancies before changing affected content.

Do not merge entire scientific or historical branches merely to retrieve individual assets.

For web scientific work, read the current Evidence-to-Claim Matrix through its canonical pointer on main: 00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT_POINTER.md and EVIDENCE_TO_CLAIM_MATRIX_CURRENT.md, following EVIDENCE_MATRIX_UPDATE_PROCEDURE_GL-07.md. Use Git references without switching the active development branch. Do not use the outdated web-branch matrix as authority. Preserve the closed bounded synthetic causal evidence and its approved conclusions. Consult current master decision locks rather than superseded historical material.

## 4. Experimental assets and access control

Experimental datasets, results and artifacts may exist outside GitHub.

Prefer authorized remote sources. Recover local assets only when strictly necessary and explicitly authorized; preserve originals and verify selected copies.

- Treat historical repositories, datasets and experimental artifacts as read-only.
- Do not modify, relocate, delete or overwrite original experimental assets.
- Do not access unrelated personal directories.
- Do not commit machine-specific absolute paths, credentials or private configuration.
- Do not upload experimental datasets without authorization.
- Record provenance and integrity information when available.
- Distinguish located artifacts from verified artifacts.
- Report missing or inaccessible material without inventing substitutes.
- Do not bulk-import local experimental data into Git.
- Do not publish data or artifacts without verifying permissions and availability.
- Never invent download links.
- Separate original artifact storage from public availability. Reuse verified versioned public links or publish only selected verified copies with explicit authorization; prefer suitable scientific repositories for large datasets and reproduction packages. Preserve originals, record provenance, integrity, correspondence and permissions, and disclose access limitations for restricted artifacts. Never expose local paths. Authorization to upload public artifacts is separate from website deployment authorization.
- Record discrepancies between manuscripts and material results.
- Keep scientific assets distinct from public explanatory assets.
- Treat Actions artifacts as subject to retention and preservation; do not assume availability.
- Do not decide licenses or contribution terms unilaterally.

Local source configuration must remain outside version control.

### Access control and least privilege

For web work use verified Cloud capabilities: read-only audit and package-scoped development, restricted network, managed credentials and least privilege. Never automatically expand permissions. Local profiles are exceptional recovery references only. Revalidate effective restrictions after authorized changes. Supervise remote Git writes separately.

## 5. Git and branch discipline

- Never develop directly on main.
- Never merge into main without explicit authorization.
- Use the approved integration branch for the relevant project.
- Create dedicated working branches according to the approved development workflow.
- Inspect repository status before making changes.
- Preserve unrelated modifications.
- Do not use destructive Git operations or force pushes without explicit authorization.
- Do not merge unrelated branches.
- Keep commits focused, traceable and associated with the relevant work package.
- Verify remote state after authorized pushes.
- Obtain explicit authorization before committing, pushing or merging; development approval alone is insufficient.
- Start each package from the latest consolidated integration state; synchronize safely without losing existing changes.
- Avoid long-lived divergent package branches and mixed-scope changes.

## 6. Work package discipline

Before implementation:

- Read the applicable AGENTS.md files.
- Read the approved work package.
- Identify authorized sources and acceptance criteria.
- Inspect the existing implementation.
- Identify dependencies, risks and unresolved decisions.

Implement only the authorized scope.

Do not expand the work package or change approved strategic, scientific, editorial or architectural decisions without authorization.

## 7. Technical autonomy

Within an authorized work package, agents may:

- Inspect relevant files and code.
- Implement approved functionality.
- Refactor code when necessary and behavior is preserved.
- Execute authorized technical validation.
- Correct implementation defects.
- Improve maintainability without changing approved behavior.

New architectural commitments, any new dependency or dependency update, scientific changes, changes to approved design or editorial decisions, and scope expansions require approval. Reading authorized sources, analyzing code and documentation, implementing approved work, running applicable technical checks and correcting defects within scope are autonomous only within verified permissions. Scientific experiments and publication always require explicit authorization.

## 8. Documentation consistency

Approved changes must be reflected in the relevant master documents.

Do not unnecessarily rewrite previously reviewed or approved material.

Maintain consistency between implementation, documentation, source references and acceptance criteria.

Record decisions, unresolved issues and deviations from the approved plan.

### Editorial source independence

Independent editorial projects retain authority over their canonical content.

Website integration must preserve approved editorial material and maintain explicit source provenance.

Do not create competing editable versions of canonical documents.

For web Learning interactive resources, use the canonical editorial specification at strategy/transformational-value-learning:05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md. Resolve and pin the authorized revision through the web Authorized Source Map before implementation; distinguish specification existence, editorial approval, implementation and validation. Do not duplicate or edit the editorial source from the web branch.

Editorial corrections must be made in the authoritative editorial source and subsequently integrated through the approved synchronization workflow.

## 9. Validation and consolidation

Before requesting closure:

- Review the complete change set.
- Execute applicable validation checks.
- Report results and limitations.
- Confirm that no unrelated changes were introduced.
- Update the work package progress record.

Do not claim successful validation when checks have not been executed.

Commit and push only according to the authorized workflow. Obtain applicable technical, functional, visual, editorial and scientific acceptance before closure; compilation alone is insufficient. Verify the accepted code and documentation in GitHub after authorized consolidation.

## 10. Publication and external actions

Development, pushing to GitHub and deployment require separate authorization. The TGCV repository was verified as public; pushing to any public branch exposes its contents even without website deployment. Keep SSH and GitHub write credentials outside agent access; any separately authorized deterministic integration job must use only its scoped managed credentials. Perform remote Git operations under supervised authorization. Do not use unrestricted sandbox access or bypass verified source-access restrictions.

Development authorization does not imply publication authorization. Apply DEC-PUB-ORG-001 and Master Plan §2.1: keep canonical scientific and editorial sources distinct from selective organizational distribution. Do not mirror the entire research repository or make production depend on personal-account URLs. Preserve provenance and permissions; organization transfer, repository creation, domain, hosting and publication each require explicit authorization. The target architecture is not an implemented capability.

Do not deploy publicly, publish releases, expose private artifacts, change repository visibility or initiate external services without explicit authorization.

Do not transmit confidential information or local experimental data to unauthorized services.

## 11. Continuity

Maintain sufficient complete, self-contained documentation to allow a new Codex session to continue from GitHub without conversation memory. Record relevant decisions with rationale, approval status, scope and affected documents. Preserve full operational procedures, restrictions and acceptance criteria; do not replace them with summaries. Apply the latest approved decisions, identify superseded ones, and report any unavailable original information explicitly. Verify actual document content, not merely file existence.

For web-related work, in each conversation that produces progress, identify decisions and requirements, update affected documents, persist changes in GitHub through the authorized supervised workflow, retrieve and verify remote content and references, and report results and outstanding issues. Do not defer persistence until package closure. If authorization is missing or persistence fails, report the blocker and do not claim consolidation. Partial persistence does not establish completeness. Maintain the current progress checkpoint together with the chronological record. This rule does not authorize commits, pushes or merges without explicit approval.

At the end of each activity or operational step, identify all affected master documents and operational instructions and update their relevant sections with approved decisions, requirements, procedures and verified results. Development Progress is the chronological record and continuity checkpoint, not a substitute for maintaining authoritative documents. Distinguish proposed, approved, implemented, verified and pending states. Persist and verify the affected documents in GitHub before declaring the activity closed; report any missing authorization or failed persistence as a blocker. Maintain documents progressively rather than deferring necessary updates to package closure. Final consolidation verifies coherence; it does not replace continuous maintenance. Avoid unnecessary duplication and preserve each document's purpose. Existing authorization boundaries remain in force.

Maintain sufficient documentation for another agent or human contributor to resume work.

At the end of each work package, report:

- Completed work.
- Modified files.
- Sources consulted.
- Validation results.
- Decisions and deviations.
- Outstanding issues.
- Git branch and commit state.
- Recommended next work package.
