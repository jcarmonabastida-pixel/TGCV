# TGCV — Repository Agent Instructions

## Current cloud-first operating rules for TGCV Web — DEC-PT0-CLOUD-001

These rules supersede earlier mandatory local execution, CLI profile and local network prescriptions for web work only. Historical controls remain evidence, not proof of cloud equivalence. WSL and CLI are optional auxiliary resources. During PT0 only explicitly authorized environment preparation is permitted; the Initial Prompt and Phase 1 development remain gated. Never expand EXEC-004.

Use the authorized work package as the unit of execution: ChatGPT prepares the specification; direction authorizes; GitHub supplies the consolidated base and dedicated branch; Codex Cloud implements and validates within scope; GitHub Actions provides authorized independent validation; ChatGPT and direction review; authorized Git consolidation and verified master updates close the package. Do not assume shared conversational context. Never develop on main. Separate implementation, commit/push/integration and publication approvals.

Verify effective remote isolation, read-only audit versus scoped development, least privilege and restricted network before real work. Instructions alone are not enforcement. Use private environment visibility, managed credentials without exposure, and verified private previews only. No automatic permission expansion, public previews or deployments. The repository is public; every push may expose content. Restricted material requires separately authorized remote storage. Local source paths are auxiliary inventory, not cloud access grants. Transfer only selected authorized verified copies; preserve originals and provenance. Do not create repositories or change visibility without approval.



## 1. Scope and authority

These instructions govern agent-assisted work in the TGCV repository.

GitHub is the authoritative source for scientific governance, canonical documentation, approved decisions and versioned implementation.

Consult the authorized source map and the current work package before making changes.

Historical documents, local repositories and experimental artifacts are complementary sources. They must not silently override canonical sources.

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

## 4. Local experimental assets

Experimental datasets, results and artifacts may exist outside GitHub.

Use only explicitly authorized local locations.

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

Use only verified, explicitly authorized technical permission profiles. Instructions do not replace sandbox enforcement. Do not use danger-full-access, automatically expand permissions, or use --add-dir to grant access to historical sources. Deny agent access to SSH credentials and GitHub CLI configuration. Keep personal directories outside authorized scope. Command network access must remain disabled in the web audit and development profiles; this does not disable Codex service connectivity. Do not use automatic approval of exceptional permissions. Require human authorization for exceptions and revalidate effective read, write and network restrictions after permission changes. Do not use unverified profiles for real work. Keep profile configuration outside Git with file mode 600. Remote Git operations requiring credentials must be performed separately under supervision.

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
- Start each package from the latest consolidated integration state; synchronize safely without losing local changes.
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

Development, pushing to GitHub and deployment require separate authorization. The TGCV repository was verified as public; pushing to any public branch exposes its contents even without website deployment. Keep SSH and GitHub credentials outside agent access. Perform remote Git operations under supervised authorization. Do not use unrestricted sandbox access or grant access to historical sources through --add-dir.

Development authorization does not imply publication authorization.

Do not deploy publicly, publish releases, expose private artifacts, change repository visibility or initiate external services without explicit authorization.

Do not transmit confidential information or local experimental data to unauthorized services.

## 11. Continuity

Maintain sufficient complete, self-contained documentation to allow a new Codex session to continue from GitHub without conversation memory. Record relevant decisions with rationale, approval status, scope and affected documents. Preserve full operational procedures, restrictions and acceptance criteria; do not replace them with summaries. Apply the latest approved decisions, identify superseded ones, and report any unavailable original information explicitly. Verify actual document content, not merely file existence.

Apply CD1-PERSIST-001 to web-related work: in each conversation that produces progress, identify decisions and requirements, update affected documents, persist changes in GitHub through the authorized supervised workflow, retrieve and verify remote content and references, and report results and outstanding issues. Do not defer persistence until package closure. If authorization is missing or persistence fails, report the blocker and do not claim consolidation. Partial persistence does not establish completeness. Maintain the current progress checkpoint together with the chronological record. This rule does not authorize commits, pushes or merges without explicit approval.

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
