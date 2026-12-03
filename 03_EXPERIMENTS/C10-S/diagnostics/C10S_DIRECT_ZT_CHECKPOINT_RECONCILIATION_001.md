# C10-S Direct-Z_T partial benchmark checkpoint reconciliation

**Disposition:** `RECONCILIATION_REQUIRED / NO_RESUME_AUTHORIZED / NO_CALIBRATION_DISPATCH`  
**Date:** 2026-12-03  
**Research branch:** `research/c10-s-accessibility-value-prototype`  
**Reviewed source commit:** `a472944a3092db5e7374ebd809112f335f1cab64`  
**Current branch head at review:** `377641c32ff23e7cc3d115ab1a262920b6429b11`

## 1. Purpose and authority

This record reconciles the nine durable assignment/observation records recovered from the interrupted run `46934444309` with the optimized source closure and the bounded calibration authorization in DEC-C10-106, as constrained by DEC-C10-107 §4.

It is a technical diagnostic only. It does not amend the scientific protocol, expand the authorized batch, authorize a second batch, waive DEC-C10-106 §6, or authorize a new dispatch.

## 2. Source verification correction

The earlier diagnostic `C10S_DIRECT_ZT_BENCHMARK_RECOVERY_AND_PERFORMANCE_DIAGNOSTIC_001.md` stated that the optimization tests had not yet been observed passing. That statement was true when written but is superseded by the later technical verification run:

- Run: `46995315242`
- Exact commit: `a472944a3092db5e7374ebd809112f335f1cab64`
- Branch: `research/c10-s-accessibility-value-prototype`
- Primary suite: 359 tests, PASS
- Clean replay suite: 359 tests, PASS
- Primary and replay source trees: byte-identical
- The new full-scan/reference partition-equivalence test was included in the passing suite.

This closes the test gate for the partition-indexing optimization. It does not establish a full-run runtime projection or statistical calibration PASS.

## 3. Recovered partial records

The interrupted benchmark run `46934444309` durably retained nine one-replicate records. Each is replicate index `00000` of a predeclared population/scenario configuration:

| Population | Scenario | Calibration identity |
|---:|---|---|
| 16 | CENTRAL-REFERENCE | `CAL-000016-DIRECT-ZT-CENTRAL-REFERENCE-00000` |
| 16 | BOUNDARY-ADVERSE-CONTROLLER | `CAL-000016-DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER-00000` |
| 64 | CENTRAL-REFERENCE | `CAL-000064-DIRECT-ZT-CENTRAL-REFERENCE-00000` |
| 64 | BOUNDARY-ADVERSE-CONTROLLER | `CAL-000064-DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER-00000` |
| 256 | CENTRAL-REFERENCE | `CAL-000256-DIRECT-ZT-CENTRAL-REFERENCE-00000` |
| 256 | BOUNDARY-ADVERSE-CONTROLLER | `CAL-000256-DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER-00000` |
| 744 | CENTRAL-REFERENCE | `CAL-000744-DIRECT-ZT-CENTRAL-REFERENCE-00000` |
| 744 | BOUNDARY-ADVERSE-CONTROLLER | `CAL-000744-DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER-00000` |
| 11,808 | CENTRAL-REFERENCE | `CAL-011808-DIRECT-ZT-CENTRAL-REFERENCE-00000` |

The tenth proposed pilot cell, N=11,808 / BOUNDARY-ADVERSE-CONTROLLER, produced no durable assignment record. It must not be represented as completed.

The nine checkpoints are partial: each configuration requires 100 assignment replicates. The old run's checkpoint bundle binds:
- plan SHA-256: `6abbe996220e364e2ffe44a2ed8aba8bf0b0d90c648f50864b7014cadaafc204`
- preflight audit SHA-256: `2e949e4789c5c80a03a88eadd030e6469ab841981ea6ecb681139a7d58a887f0`
- source-closure SHA-256: `59d9c5747e4e7bf82813106f1b0c26bd09878f540c9c34e632cd4eb08b2d8d27`

The checkpoint and payload artifacts from run `46934444309` remain the immutable recovery sources. Their downloaded ZIP hashes were independently recomputed and match the retained diagnostic: checkpoint/budget ZIP `26d406ec3253816ddcb5fc3c87cd64e55a0f2329a70b52ebd968323fc90f4e69`; payload ZIP `79a6e001b80facd1afe8199e6d944baed2fde6f3635a64bf76d2541ceca66f52`. All nine checkpoint JSON `checkpoint_sha256` values also recompute successfully using the checkpoint module's canonical sorted-key JSON digest. Each checkpoint contains exactly one row, `completed=false`, `last_block=1`, and the row ID is the deterministic contiguous prefix `...-00000`. Across all nine, plan, audit, source-closure and root-seed commitments are identical; the nine row-level assignment seed commitments are distinct.



## 3A. Artifact-level integrity checks performed on 2026-12-03

The checkpoint/budget ZIP and the payload ZIP were downloaded from the original run artifacts and inspected locally. Their SHA-256 values match the values recorded in the recovery diagnostic and the artifact metadata. The payload's embedded preflight report states:
- `disposition=PASS`;
- `assignment_draws_generated=false`;
- `potential_outcomes_generated=false`;
- `confirmatory_execution_authorized=false`;
- `legacy_theta_a_bank_consumed=false`;
- `seed_domains_unique=true`.

The preflight plan digest is exactly `6abbe996220e364e2ffe44a2ed8aba8bf0b0d90c648f50864b7014cadaafc204), correcting the transcribed digest in the first version of this reconciliation note. The same digest is present in all nine checkpoints. All nine checkpoint self-digests validate; every checkpoint contains one durable row and is marked incomplete. The nine assignment IDs are unique and each is the first deterministic replicate index (`00000`) for its population/scenario checkpoint. The nine row-level assignment seed commitments are distinct, while the root-seed commitment is shared as expected for this calibration batch.

The row-level `roster_sha256` is emitted by the runner from `experiment.roster_build.roster.cluster_roster_sha256`. The preflight report separately exposes `cluster_roster_sha256`, `world_roster_sha256`, `cluster_map_sha256` and `partition_sha256` for each population. These values are not interchangeable merely because their names are similar. The row-level roster digest is not equal to the preflight's population-level cluster-roster or world-roster digest in the nine examined cases. This is not yet evidence of corruption: the serialization and scope may differ between the source-world preflight and scenario-specific experiment roster. However, the binding between those layers must be demonstrated from the builder and experiment source before the roster/partition provenance gate can be marked PASS.

The payload report confirms the plan has the frozen 74-configuration shape (34 at N=16 and 10 at each larger N), with 100 replicates per configuration and the approved population sizes. The nine observed scenario labels are CENTRAL-REFERENCE and BOUNDARY-ADVERSE-CONTROLLER; they are named in the authorized plan's scenario selection policy. A complete source-level mapping from each `scenario_sha256` to its exact scenario definition and the corresponding population-plan cell is still required before the nine records can be counted as part of the 7,400.


## 3B. Follow-up source-to-record provenance audit

The original runner source at commit `1f3bed8fdd38134d3c1b4f9aa45c288f8ac54e7c` resolves the apparent roster mismatch:

- `run_direct_zt_potential_chain(scenario_plan)` constructs the scenario-specific experiment (runner lines 237–238).
- The assignment randomization config takes `cluster_roster_sha256` from `experiment.roster_build.roster.cluster_roster_sha256` (lines 271–280).
- The persisted row writes `roster_sha256` from that exact same object (lines 322–336).
- The scenario-specific `cluster_by_unit` map is also built from that experiment roster (lines 244–248).

Therefore the row-level roster hash is not intended to equal the preflight's population-level `cluster_roster_sha256` or `world_roster_sha256`. These are distinct provenance objects. The source-level dataflow is explicit, so the prior apparent mismatch is resolved as a comparison of different layers, not a demonstrated defect.

For all nine records, an independent comparison against the same population's preflight audit confirms exact equality of:
- `n_units`;
- `cluster_count`;
- `effective_cluster_count`;
- `hoeffding_radius_95`.

The row-level roster hash is also identical across both recovered scenarios at each population size, as expected from the runner's shared scenario-population roster construction. It changes across population sizes. This supports internal consistency but does not make it interchangeable with the source-world preflight roster hash.

The frozen calibration plan's `sample_size_scenario_ids` explicitly includes both recovered scenario IDs: `DIRECT-ZT-CENTRAL-REFERENCE` and `DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER`. The old runner's scenario-selection code selects these IDs at larger population sizes; at N=16 it includes the full grid. Thus the recovered scenario labels are members of the declared sample-size scenario set.

The runner persists `scenario_sha256` directly from the selected `DirectZTDGPScenarioSpec`; that specification's validator recomputes its digest from the scenario ID, factor, level, role, deployment config, trajectory config and design identity. The row similarly persists `parameterization_sha256` directly from the constructed experiment's `parameterization_manifest`. This establishes the source-code binding of both fields. However, an independent recomputation of all nine scenario digests and parameterization-manifest digests from the exact old source closure has not yet been performed. That remains the final record-level provenance check before counting the nine toward the 7,400.

The optimized-commit read-only preflight was also re-run automatically after the diagnostic update:
- Run `47013274427`, exact commit `8a4cdf6c377af02943b5dbc852246d4df99f63de`;
- disposition `PASS`, elapsed 26.552 seconds;
- plan digest unchanged: `6abbe996220e364e2ffe44a2ed8aba8bf0b0d90c648f50864b7014cadaafc204`;
- `assignment_draws_generated=false`;
- `potential_outcomes_generated=false`;
- `confirmatory_execution_authorized=false`;
- preflight artifact ZIP SHA-256: `d2b6414cf60318d8767cc37576ad6b7f6c5c4616ad9717db00ab8b9e3ea9fd99`.

This is a fresh read-only preflight PASS only. It does not authorize or execute calibration.


## 3C. Historical execution trace and assignment-seed recomputation

The original run metadata confirms:
- run `46934444309`;
- branch `research/c10-s-accessibility-value-prototype`;
- event `workflow_dispatch`;
- exact `head_sha=1f3bed8fdd38134d3c1b4f9aa45c288f8ac54e7c`;
- workflow `.github/workflows/c10-s-direct-zt-calibration.yml`;
- terminal status `cancelled` after the nine durable rows.

The original job log contains nine successful `potential_chain_ready` events, one for each recovered row's population/scenario pair. In the exact historical source:
- scenario specs validate their digest when the scenario set is constructed;
- `run_direct_zt_potential_chain` constructs the Need_preZ census, source materialization and authenticated roster, then calls `build_direct_zt_dgp_parameterization_manifest`;
- the parameterization manifest validates its own digest before the potential chain returns;
- the runner emits `potential_chain_ready` only after that function returns, and writes the row only afterwards.

Consequently, all nine persisted `scenario_sha256` and `parameterization_sha256` values passed the exact historical implementation's in-run validation before their rows were written. This is source-and-execution-trace validation, not a second independent implementation of those digest calculations. The historical log also confirms the ninth row's chain completed; the tenth proposed cell (N=11,808 / BOUNDARY-ADVERSE-CONTROLLER) did not reach `potential_chain_ready` and has no checkpoint row.

The assignment seed commitments were independently recomputed from the fixed calibration root seed recorded in the original job log, using the exact runner derivation namespace `TGCV-C10S-DIRECT-ZT-CALIBRATION-RUN:` and the label `R_ASSIGN:{n}:{scenario}:{replicate}`. Results:
- root seed SHA-256 matches the checkpoint root-seed commitment;
- all nine row-level assignment seed commitments recompute exactly;
- all nine assignment IDs match the deterministic `CAL-{n}-{scenario}-00000` identity;
- all nine IDs and assignment seed commitments are unique;
- all nine rows are replicate index `00000`, within the frozen 100-replicate configuration;
- all nine population/scenario pairs are members of the frozen 74-configuration plan (the two selected scenarios at each of N=16, 64, 256 and 744, and the central-reference scenario at N=11,808).

This closes the historical identity and frozen-plan membership audit for the nine durable records. They can be accounted for as **9 of the 7,400 authorized assignment records**, not as a separate pilot added on top. The remaining unique assignment-record budget is therefore **7,391**, conditional only on preserving this explicit historical accounting in the amended execution/recovery contract. The missing tenth pilot cell remains ungenerated and is not counted.

## 3D. Consequence for continuation and migration

The code comparison from the old run commit `1f3bed8fdd38134d3c1b4f9aa45c288f8ac54e7c` to optimized source `a472944a3092db5e7374ebd809112f335f1cab64` contains only two changed files:
- `c10s_direct_zt_isolation_evidence.py`: component-indexed resource/edge assembly replaces repeated component-wide scans;
- `test_c10s_direct_zt_isolation_evidence.py`: a reference full-scan equivalence test was added.

No calibration builder, scenario, estimator, checkpoint, assignment, or observation code changed. The optimized partition test checks byte-for-byte equivalence of resource membership, interference membership and canonical cluster digests. The 65/65 structural preflight comparison across all five population sizes also found identical population, graph, partition, roster and calibration-plan identities.

This makes a provenance-preserving checkpoint migration technically plausible, but it does not waive the current workflow's exact-commit check. Directly supplying run `46934444309` as `resume_run_id` remains invalid. A governed migration must:
1. validate the original checkpoint bundle and its historical identity unchanged;
2. independently rebuild the optimized source-world/roster/parameterization identities and compare them to the nine historical rows;
3. create a migration manifest that retains the original run ID, source commit, source-closure hash, checkpoint hashes and all nine assignment IDs;
4. import the nine rows without regenerating or renumbering them, while binding the migrated checkpoint to the optimized source closure;
5. amend the workflow's hard-coded ten-record/7,390 pilot assumptions to the reconciled nine-record/7,391 state;
6. ensure clean replay independently regenerates the same nine identities from the same deterministic seeds and compares exact outputs, without counting replay rows as additional authorized identities.

Until those migration and workflow changes are reviewed and committed, no continuation run is valid.

## 4. Authorized-count interpretation

DEC-C10-106 §9 authorizes exactly 74 configurations × 100 assignment replicates = 7,400 records. DEC-C10-107 §4 states that the proposed ten-record benchmark split was an implementation proposal, not an amendment to the frozen design. Benchmark records may be counted inside the 7,400 only when their exact configuration and identity mapping are demonstrated to be part of the DEC-C10-106 plan; they may never be added on top.

The nine recovered identities appear to map to nine predeclared configurations, and each uses replicate index `00000`. This is a necessary but not sufficient reconciliation. Before counting them, an audit must independently verify for every record:
1. exact configuration membership in the frozen 74-configuration plan;
2. exact replicate index and deterministic assignment identity derivation;
3. population, scenario, roster and cluster-partition binding;
4. plan, seed commitment, DGP/potential-outcome and observation provenance;
5. absence of duplicate identity in any other retained artifact;
6. consistency of the row and checkpoint payload hashes.

If all six checks pass, the nine records can be accounted for within—not in addition to—the 7,400 authorized records. The remaining record budget would then be 7,391. This arithmetic is conditional on the audit; it is not an authorization to generate those records.

The missing tenth pilot cell is not a tenth durable record and does not create an additional identity entitlement. The current workflow's hard-coded expectation of ten benchmark records and 7,390 remaining records is therefore not compatible with the recovered state without an explicit, reviewed workflow/recovery amendment.

## 5. Source-closure incompatibility

The recovered checkpoints bind the old source closure and run commit `1f3bed8fdd38134d3c1b4f9aa45c288f8ac54e7c`. The optimized implementation is at `a472944a3092db5e7374ebd809112f335f1cab64`.

The optimization preserves the intended DGP and partition semantics, and its reference-equivalence tests pass. Nevertheless, the checkpoint source-closure hash differs from the optimized commit's closure. The current calibration workflow explicitly requires the resume run's `head_sha` to equal the dispatched `github.sha`, and validates the benchmark report against the current preflight and source-closure hashes.

Therefore:
- do not pass run `46934444309` as `resume_run_id` to the current complete-stage workflow;
- do not edit checkpoint metadata or rewrite old hashes to make the bundle appear current;
- do not copy old checkpoints into a new source closure without a separately audited migration/reconciliation procedure;
- do not regenerate the nine assignment identities merely to satisfy the current ten-record benchmark assertion.

A valid continuation must preserve both historical provenance and current-source provenance explicitly.

## 6. Performance evidence and limits

The interrupted run measured approximately 2,487.807 seconds (41.46 minutes) to construct the N=11,808 central-reference potential chain. The second N=11,808 scenario was cancelled before a durable row or completed chain event. No valid ten-record benchmark report or complete-run estimate was produced.

The optimized partition implementation passed 359 primary and 359 clean-replay tests. This is a verified correctness result, not a measured end-to-end speedup. The previous diagnostic's claim of a roughly 4.2× improvement concerned the read-only preflight timing only; it must not be extrapolated to full calibration runtime.

The full authorized primary-plus-replay workload must still be shown to fit the 180-minute / 7 GB ceiling. DEC-C10-106 §6 requires representative actual builder/runner benchmarking and a resource projection. A non-assignment timing fixture can inform this gate, but cannot replace it if the representative calibration builder/runner path is not measured.

## 7. Workflow side-effect audit

The current branch's workflow definitions were inspected before this reconciliation commit.

For a push to `research/c10-s-accessibility-value-prototype`:
- `c10-s-direct-zt-calibration.yml` runs only its read-only registration/preflight job; the calibration job is restricted to an explicitly confirmed `workflow_dispatch`.
- `c10-s-theta-a-confirmatory-execution.yml` runs only a registration step on push; its assignment jobs require a separately confirmed manual dispatch on `research/c10-s-consolidation-draft`.
- `c10-s-theta-a-confirmatory-technical-validation.yml` runs only a registration step on push; its preflight is manual-dispatch-only and branch-gated.
- Other reviewed C10-S push workflows are restricted to different named branches or path filters and do not match this branch push.

No push-triggered workflow on this branch is intended to generate assignments or outcomes. Any resulting automatic runs must nevertheless be inspected to confirm their actual jobs and disposition.

## 8. Required gates before any continuation

1. CLOSED: the historical-versus-optimized identity audit passed for all nine records (run `47015804968`); seed, scenario, parameterization, roster and statistical-support bindings were independently recomputed.
2. CLOSED for the recovered checkpoint bundle: nine unique identities are verified and accounted for once within the 7,400 ceiling; 7,391 identities remain.
3. Define and review a provenance-preserving checkpoint migration/continuation contract. Preserve original run, commit, source-closure hash, checkpoint hashes and nine identities; bind all subsequent work to the optimized source without rewriting historical provenance.
4. Implement a separately gated, non-executing migration stage with immutable origin manifest; the current benchmark and complete stages cannot safely consume the historical bundle.
5. Replace the ten-record/7,390 benchmark assumption with a design that accounts for nine existing records and 7,391 remaining identities, without generating duplicate replicate-00000 rows or a tenth pilot identity.
6. Establish representative optimized-source builder/runner performance and a defensible full primary-plus-clean-replay projection within 180 minutes and 7 GB, without using the assignment-generating benchmark stage.
7. Re-run the exact-source read-only preflight and all DEC-C10-106 §6 gates, including statistical operating criteria and DGP/source fidelity.
8. Obtain a fresh explicit dispatch confirmation after presenting the exact commit, plan digest, run design, resource projection and remaining identity count.

## 9. Current disposition

```text
partition_optimization_tests = PASS
historical_nine_records = PRESERVED / IDENTITY_EQUIVALENCE_PASS
historical_checkpoint_resume_on_optimized_commit = BLOCKED_PENDING_MIGRATION_ARTIFACT_AND_CONTINUATION_CONTRACT
nine_records_counted_within_7400 = 9_OF_7400_ACCOUNTED / MIGRATION_CONTRACT_ACCEPTED
remaining_unique_assignment_records = 7391
assignment_seed_commitments = VERIFIED_9_OF_9
historical_vs_optimized_identity_audit = PASS (run 47015804968)
scenario_parameterization_roster_digests = RECOMPUTED_AND_MATCHED_9_OF_9
historical_scenario_and_parameterization_validation = INDEPENDENTLY_RECOMPUTED_AND_VERIFIED_9_OF_9
ten_record_benchmark_contract = MUST_BE_AMENDED_TO_NINE_HISTORICAL_RECORDS
checkpoint_migration = IMPLEMENTED / UNIT_TESTS_PASS / NOT_DISPATCHED
full_primary_plus_replay_runtime = NOT_ESTABLISHED
DEC_C10_106_SECTION_6 = NOT_YET_CLOSED
latest_read_only_preflight = PASS (run 47019855444; exact commit 6b00acd87dd1ad625c296a8b3184d11a159b5fd3)
calibration_dispatch = NOT_AUTHORIZED
confirmatory_execution = NOT_AUTHORIZED
scientific_status_change = NOT_AUTHORIZED
```

**Next permitted action:** resolve the default-branch registration constraint for the isolated migration workflow, then obtain a separate explicit `confirm_migration=true` dispatch confirmation. Do not invoke the existing benchmark or complete stage. No assignment generation, outcome generation, calibration dispatch, confirmatory execution, or canonical/main update is authorized by this record.


## 3E. Independent historical-versus-optimized identity audit

The dedicated read-only audit workflow completed successfully:

- Audit commit: `5d94582883a449f482a615b5af6b30a94886f66c`
- Run: `47015804968` — `success`
- Historical source: `1f3bed8fdd38134d3c1b4f9aa45c288f8ac54e7c`
- Optimized source: `a472944a3092db5e7374ebd809112f335f1cab64`
- Original payload source: run `46934444309`
- Retained audit artifact: `c10s-historical-checkpoint-identity-audit-5d94582883a449f482a615b5af6b30a94886f66c-47015804968`
- Artifact SHA-256: `fba5bd794348d9549abc967218e2831b869c9c78948da9efe7729c7caa741971`

Both independent reports (`historical` and `optimized`) returned `disposition=PASS` and the same audit digest, `2e949e4789c5c80a03a88eadd030e6469ab841981ea6ecb681139a7d58a887f0`. The workflow also asserted equality between both reports for all nine checkpoint identities and all five population-level audit structures.

For each of the nine rows, the audit independently recomputed and verified:
- deterministic assignment identity and row-level assignment-seed commitment;
- scenario specification digest;
- DGP parameterization-manifest digest;
- authenticated cluster-roster digest;
- cluster count, effective cluster count and Hoeffding radius;
- membership in the frozen plan and uniqueness across the recovered nine records.

The historical and optimized reports agree on all nine records and every reconstructed population/scenario binding. Both reports explicitly state that the identity-audit operation itself generated no new assignments, potential outcomes or observations (`assignment_draws_generated=false`, `potential_outcomes_generated=false`, `observations_generated=false`). These flags describe the audit run only; the nine historical checkpoint rows retain their previously generated assignment/observation results.

This closes the historical-to-optimized identity-equivalence gate for the nine recovered records. Together with the previously verified 9/9 seed commitments and frozen-plan membership, the nine records are accounted for inside the single authorized 7,400-record ceiling. The remaining unique assignment-record count is **7,391**. This accounting does not authorize continuation or dispatch.

The push-triggered workflows associated with audit commit `5d945828...` were also inspected:
- Direct-Z_T calibration: read-only DEC-C10-106 preflight succeeded; assignment/calibration job was skipped.
- Theta_A technical validation: registration step only; read-only validation job skipped.
- Theta_A confirmatory evaluation: registration step only; identity verification, assignment execution and sealing jobs skipped.

No assignment or confirmatory execution was launched by these automatic workflows.


## 3F. Resume-contract and benchmark-path audit

A read-only inspection of the current calibration runner, checkpoint loader, workflow and original run 46934444309 establishes three further constraints.

### Current benchmark mode is not a read-only performance probe

In run_c10s_direct_zt_calibration.py, benchmark_only=True:
- selects two pilot scenarios at each of the five population sizes (ten cells);
- calls run_direct_zt_potential_chain for each selected cell;
- sets replicate_limit=1;
- calls materialize_direct_zt_assignments;
- calls estimate_direct_zt_observed_arm;
- persists the resulting replicate row and checkpoint.

It therefore generates potential-chain outputs, assignments and observations. It is not a non-assignment benchmark. The workflow and runtime projection hard-code pilot_records=10 and remaining_after_pilot=7390. Re-running this mode after accounting for the nine historical identities would regenerate the same deterministic replicate-00000 identities for those nine cells and would additionally create the previously missing N=11,808 adverse-controller identity. That is not an acceptable way to benchmark or migrate the recovered records.

**Disposition:** do not dispatch the current benchmark stage.

### Current complete-stage resume contract rejects the historical run

The workflow's complete stage requires the resume run to:
- have the exact same head_sha as the new dispatch;
- be on research/c10-s-accessibility-value-prototype;
- be a workflow_dispatch event from .github/workflows/c10-s-direct-zt-calibration.yml;
- contain the exact expected checkpoint, budget-ledger and runtime-benchmark artifacts.

The recovered run 46934444309 is bound to historical commit 1f3bed8fdd38134d3c1b4f9aa45c288f8ac54e7c, not optimized commit a472944a3092db5e7374ebd809112f335f1cab64. It was cancelled in the benchmark step and its retained payload contains no runtime-benchmark report or budget ledger. It cannot satisfy the current complete-stage contract.

The checkpoint loader also requires exact equality of the checkpoint's source-closure hash with the current runner's expected source closure. Direct restoration is therefore correctly blocked.

### Required migration shape

A compliant migration must be a separate, explicitly gated, non-executing operation that:
1. downloads and validates the immutable original run artifacts;
2. rechecks the nine original checkpoint hashes and the PASS identity-audit report;
3. creates a derivative checkpoint bundle without altering the original artifact or any historical row;
4. carries an explicit migration manifest linking each derivative checkpoint to its original checkpoint SHA-256, historical run ID, historical commit and historical source-closure SHA-256;
5. binds the derivative checkpoint's execution identity to the optimized source closure while preserving the original provenance as a distinct immutable origin record;
6. proves that all nine assignment IDs and row payloads are byte-for-byte unchanged and that no tenth identity is introduced;
7. produces a migration artifact/run identity that the later complete-stage workflow can validate without pretending it was the original benchmark run.

The complete-stage validator must then explicitly accept this governed migration artifact as a recovery source, while rejecting ordinary cross-commit benchmark runs. It must not weaken the exact-commit check for normal benchmark resumes.

### Runtime evidence available from the interrupted run

The original job log records potential_chain_ready times for the nine recovered cells: N=16 (0.113 s each), N=64 (0.346–0.347 s), N=256 (2.025–2.067 s), N=744 (12.093–12.204 s), and N=11,808 central-reference (2,487.807 s). The N=11,808 adverse-controller chain was started but did not reach potential_chain_ready before cancellation. These are historical measurements from the old source closure, not a validated optimized-source runtime projection. The optimized preflight improvement (about 4.2×) must not be applied as a multiplier to full-chain timing.

The interrupted run's retained payload has the nine checkpoints and original read-only preflight, but no direct-zt-runtime-benchmark.json or budget-ledger.json. Thus the full primary-plus-replay runtime and 7 GB resource ceiling remain unproven.

**No new assignments, potential outcomes or observations were generated during this resume-contract inspection.**


## 3G. Accepted migration contract and isolated implementation

The user accepted the provenance-preserving migration contract in the coordination session on 2026-12-03. The accepted contract is recorded at:

`03_EXPERIMENTS/C10-S/diagnostics/C10S_DIRECT_ZT_CHECKPOINT_MIGRATION_CONTRACT_DRAFT_001.md`

Its status is `ACCEPTED TECHNICAL CONTRACT / IMPLEMENTATION IN PROGRESS / NO MIGRATION DISPATCH AUTHORIZED`. The contract retains the original historical provenance, requires only two derivative identity bindings to change, mandates a one-to-one manifest, and requires independent verification. It explicitly preserves the nine/7,391 accounting and rejects the former ten/7,390 benchmark assumption.

Implementation was committed on the research branch:

- Implementation commit: `6b00acd87dd1ad625c296a8b3184d11a159b5fd3`
- Migration module: `03_EXPERIMENTS/C10-S/harness/c10s_direct_zt_checkpoint_migration.py`
- Migration tests: `03_EXPERIMENTS/C10-S/harness/test_c10s_direct_zt_checkpoint_migration.py`
- Isolated workflow: `.github/workflows/c10-s-direct-zt-checkpoint-migration.yml`

The module verifies the three immutable historical ZIPs (checkpoint/budget, payload/preflight, and historical-versus-optimized identity audit), validates the budget ledger and nine original checkpoints, creates derivative files with only `source_closure_sha256` and `audit_sha256` rebound to the exact target preflight, and writes a self-digested manifest. A separate verifier reopens both original archives and derivative files and rejects any changed row, unrecognized entry, identity mismatch, or digest discrepancy. The module does not import or call the calibration runner.

Automated branch-push validation completed:

- Workflow run `47019855491`: `success`
- Migration-only unit tests: `5/5 PASS`
- Python compilation: `PASS`
- The migration job itself was skipped on push; no migration was executed.

The same commit's existing Direct-Z_T workflow completed its read-only preflight:

- Run `47019855444`: `success`
- Read-only DEC-C10-106 preflight: `PASS`
- Assignment/calibration job: `skipped`

Theta_A push workflows ran registration-only steps; their execution jobs were skipped. No assignment, potential outcome, observation, calibration or confirmatory execution was initiated by these push workflows.

The three historical ZIPs were downloaded and their SHA-256 values independently matched the frozen values in this reconciliation. The original nine checkpoint files are present in both checkpoint and payload ZIPs with byte-identical contents. This verifies the immutable inputs; it does not yet verify a migration output because no migration dispatch has occurred.

### Dispatch registration constraint

The new workflow file currently exists on `research/c10-s-accessibility-value-prototype`; the corresponding path does not exist on `main`. No default-branch workflow registration or other main write was performed. Therefore the manual-dispatch entry point has not been registered in the canonical default branch. This is a separate operational prerequisite, not a reason to bypass the explicit migration confirmation.

### Updated disposition

```text
migration_contract = ACCEPTED
migration_implementation = COMMITTED_ON_RESEARCH_BRANCH
migration_unit_tests = PASS (5/5; run 47019855491)
migration_workflow_push_validation = PASS
target_read_only_preflight = PASS (run 47019855444; commit 6b00acd87dd1ad625c296a8b3184d11a159b5fd3)
historical_source_artifacts = SHA256_VERIFIED
historical_checkpoint_copies = BYTE_IDENTICAL_9_OF_9
migration_artifact = NOT_CREATED
migration_dispatch_registration_on_main = PENDING / NO_MAIN_WRITE_AUTHORIZED
migration_dispatch = NOT_AUTHORIZED
historical_records_counted = 9_OF_7400
remaining_unique_assignment_records = 7391
runtime_primary_plus_replay = NOT_ESTABLISHED
DEC_C10_106_SECTION_6 = NOT_YET_CLOSED
calibration_dispatch = NOT_AUTHORIZED
confirmatory_execution = NOT_AUTHORIZED
scientific_status_change = NOT_AUTHORIZED
```

**Next permitted step:** decide whether to authorize the narrowly scoped default-branch registration needed to expose the migration workflow for manual dispatch. Even after that registration, the migration itself requires its own explicit `confirm_migration=true` confirmation. No calibration authorization follows from either step.


## 3H. Successful historical checkpoint migration and calibration-readiness reconciliation

**Migration run:** `47024621462`  
**Migration source commit:** `0e5cb5b8324a7fbb0a9f46c0e0b645697c9a2daf`  
**Workflow:** `.github/workflows/c10-s-direct-zt-checkpoint-migration.yml`  
**Migration artifact ID:** `15679644920`  
**Artifact ZIP SHA-256:** `1a629f6a1b2177570d6c6f3568c68933290d0a5f6e556373637bfc14547d8f30`  
**Manifest SHA-256:** `0a477bc8e71e75627ecd279cfb9be4bc60946eccb8b937965d9ac8b1253c0beb`  
**Verification report SHA-256:** `ae5f4ddc10c87f8a8d01a069df18233c81adbc985ae83d52765e5981f56232b0`

The manually dispatched migration completed with `success`. All 12 migration steps completed successfully, including immutable historical artifact validation, exact-commit read-only preflight, migration unit tests, derivative checkpoint creation, independent reopening/verification of all original and derivative checkpoints, and distinct artifact publication.

The published artifact was downloaded and inspected independently. It contains exactly nine derivative checkpoint JSON files, `migration-output/migration-manifest.json`, `migration-verification.json`, and `target-direct-zt-preflight.json`. The verification report states:

```text
disposition = PASS
scope = NON_EXECUTING_CHECKPOINT_MIGRATION
source_checkpoints_verified = 9
derivative_checkpoints_verified = 9
unique_assignment_identities = 9
new_assignments_generated = 0
remaining_unique_assignment_records = 7391
```

The manifest binds all nine source checkpoints one-to-one to nine derivatives, preserves the historical origin (run `46934444309`, source commit `1f3bed8fdd38134d3c1b4f9aa45c288f8ac54e7c` and original source-closure digest), and binds the derivatives to the target research source closure and exact plan. The manifest's side-effect flags are all false: no assignment draws, calibration, potential outcomes, observations or confirmatory execution were generated by migration.

The target preflight embedded in the artifact is `PASS` and has:
- Plan SHA-256: `6abbe996220e364e2ffe44a2ed8aba8bf0b0d90c648f50864b7014cadaafc204`.
- Preflight audit SHA-256: `ba45769fdc4894c7ec14d535caab496df2adce5f2c60f0c60b86b8ff61a26bf1`.
- Target source-closure SHA-256: `19b8b075da33deda634808c40906d36792d4cfa579c4346a808d4d576d6e6df5`.
- Five population audits (N=16, 64, 256, 744, 11,808), with all 13 source/support checks true at every size.
- Balanced four-cell ENABLED × initial-admission support, normalized q_X, source-derived graph partitions and authenticated rosters, and unique seed-domain commitments.
- Effective cluster counts 4, 16, 64, 186 and 2,952; corresponding Hoeffding radii 2.7162, 1.3581, 0.6791, 0.3983 and 0.1000.

This closes the historical checkpoint migration and confirms the current read-only source/support preflight. It does **not** close DEC-C10-106 §6 as a whole.

### Calibration readiness after migration

| DEC-C10-106 §6 condition | Current disposition | Evidence / remaining work |
|---|---|---|
| 1. DGP source fidelity | `PASS — READ-ONLY PREFLIGHT` | All source-coverage, dependency-fingerprint, graph/partition, signed-roster and shared-resource checks pass at all five population sizes. |
| 2. Population and support | `PASS — READ-ONLY PREFLIGHT` | Balanced factorial support, q_X normalization, effective cluster counts and actual Hoeffding radii are recorded. |
| 3. Statistical operating criteria | `OPEN / NOT YET CLOSED` | The plan declares the seven-point effect grid and the runner defines coverage, type-I error, sign recovery and abstention summaries. The calibration operating-characteristic curves do not yet exist; no single minimum relevant effect is to be invented. The pre-dispatch record still needs an explicit criteria/outputs audit. |
| 4. Scenario selection | `PARTIAL — PLAN BOUND, ROLE AUDIT PENDING` | The plan binds 74 configurations (34 at N=16 and 10 at each larger N). Verify the exact selected scenario IDs and preservation of null/no-attempt, adverse, no-first-stage, alternative-path, interference and measurement-abstention challenges against DEC-C10-105/106. |
| 5. Replication and seeds | `PASS — PLAN AND IDENTITY ACCOUNTING` | 100 assignment replicates per configuration; five named seed domains are unique; no legacy theta_A bank consumed; nine historical identities are counted inside the 7,400, leaving 7,391 unique identities. |
| 6. Measurement | `PARTIAL — CONTRACT TESTED, PRE-DISPATCH BINDING TO RECONFIRM` | Ideal-complete S3 and t0=0/T*=3/K=3 are in the design; unresolved measurement must abstain. Confirm exact measurement settings and fail-closed tests in the final source-bound audit. |
| 7. Resource budget | `OPEN — BLOCKS DISPATCH` | No optimized-source, end-to-end builder/runner runtime and resource projection has been accepted for the complete primary plus clean replay within 180 minutes and 7 GB. Historical old-source timings and preflight speed are not substitutes. |
| 8. Workflow identity | `IMPLEMENTED — INTEGRATION REVIEW REQUIRED` | Dedicated research-branch workflow exists, rejects main, requires `confirm_calibration=true` and exact source commit, and binds preflight to code/plan hashes. Its recovery path has not yet been reconciled with the migrated checkpoints. |
| 9. Read-only audit | `PASS FOR MIGRATION TARGET / FINAL DISPATCH AUDIT PENDING` | The target preflight and its digest are preserved in the migration artifact. A final audit must bind the eventual benchmark method, migration recovery, exact workflow blob and dispatch commit together. |

### Critical benchmark/recovery incompatibility discovered

The current calibration workflow's `benchmark` stage is **not read-only**. It calls the calibration runner with `--benchmark-only`; that mode executes the potential chain, draws assignments, generates observed-arm outcomes, writes checkpoints and creates ten pilot assignment records. The workflow then assumes `pilot_records=10` and `remaining_after_pilot=7390`.

That assumption predates the accepted nine-record migration. Re-running the current benchmark would collide with the nine already-accounted `replicate=00000` identities (and would create the previously missing tenth pilot identity). The current `complete` recovery path also expects a benchmark run from the exact same source commit, a conventional checkpoint/budget bundle and a runtime-benchmark report; it does not yet accept the migration artifact as a recovery source.

**Do not dispatch the current benchmark stage.** It is not a safe technical-only benchmark and its 10/7,390 accounting is incompatible with the current 9/7,391 state.

### Next permitted implementation sequence

1. Preserve this migration artifact and its nine identity mappings as the immutable recovery input; do not rerun or rewrite them.
2. Reconcile the benchmark design with DEC-C10-107: either implement and audit a genuinely non-assignment technical benchmark, or explicitly design a benchmark whose assignment records are unique and included within the same 7,400. Do not silently restore the old 10/7,390 assumption.
3. Ensure the benchmark measures representative optimized-source builder/runner costs and supports a defensible projection for the complete primary plus clean replay, wall time, concurrency, memory and artifact volume. A preflight-only timing is insufficient.
4. Amend the recovery workflow to accept the migration manifest and derivative checkpoints under strict one-to-one provenance checks, while retaining exact-commit checks for ordinary benchmark resumes.
5. Complete the scenario-role, statistical-criteria and measurement audit; then run the final read-only pre-dispatch audit on the exact candidate commit and plan.
6. Only if every DEC-C10-106 §6 condition is recorded PASS should the user be asked to confirm the single bounded calibration dispatch.

```text
historical_checkpoint_migration = PASS (run 47024621462; 9 source + 9 derivatives)
migration_artifact = 15679644920
migration_manifest_sha256 = 0a477bc8e71e75627ecd279cfb9be4bc60946eccb8b937965d9ac8b1253c0beb
historical_records_counted = 9_OF_7400
remaining_unique_assignment_records = 7391
read_only_dgp_source_and_support_preflight = PASS
statistical_operating_criteria = OPEN
scenario_role_audit = PARTIAL
measurement_pre_dispatch_binding = PARTIAL
optimized_builder_runner_runtime_and_resource_projection = OPEN
benchmark_resume_migration_integration = OPEN
DEC_C10_106_SECTION_6 = NOT_YET_CLOSED
calibration_dispatch = NOT_AUTHORIZED_PENDING_ALL_SECTION_6_GATES
confirmatory_execution = NOT_AUTHORIZED
scientific_status_change = NOT_AUTHORIZED
```

**Next operation:** implement the non-duplicating benchmark/recovery path, beginning with a source-level design review of the current runner's benchmark mode and the nine migrated checkpoint identities. No assignment generation is authorized by this reconciliation.


### Migration binding consequence for the final candidate commit

The current migration artifact is correctly bound to source closure `19b8b075da33deda634808c40906d36792d4cfa579c4346a808d4d576d6e6df5` and audit `ba45769fdc4894c7ec14d535caab496df2adce5f2c60f0c60b86b8ff61a26bf1` at commit `0e5cb5b8324a7fbb0a9f46c0e0b645697c9a2daf`. The preflight source closure explicitly hashes the runner and calibration workflow. Therefore any subsequent change to either (or to another included source file) creates a new source-closure/audit identity; the present derivative checkpoints cannot be consumed unchanged by that new identity.

After the benchmark/recovery implementation is finalized, a **single final non-executing migration/rebinding** of these same nine historical checkpoints will be required against the final candidate commit and its read-only preflight. This must preserve the same nine assignment IDs and row payloads; it must not generate or add any assignment.

The current migration ZIP intentionally contains no runnable budget-ledger file or runtime-benchmark report. Its manifest does preserve the original historical budget-ledger file digest, ledger digest and elapsed time (`3043.131721383` seconds). The recovery implementation must explicitly decide how to carry that historical elapsed time into the new source-bound cumulative primary+replay budget ledger, with provenance, rather than silently resetting the budget or assuming the migration ZIP already contains a compatible ledger.


## 3I. Fail-closed DEC-C10-106 dispatch gate and benchmark recovery design

**Guard-hardening source commit:** `d88321563ff70af7ad1e7b4ad2b03e86e9b541ba`  
**Read-only preflight run:** `47029149579` — `success`; calibration execution job `skipped`.  
**Preflight artifact:** `15682479644`  
**Artifact ZIP SHA-256:** `8db6b64ae02d38e560c9c15d7486da85bfcbdb4d5156677883ac4414cd942822`  
**Audit SHA-256:** `118c9374bc77cad5babda3f1afe0896e82a773f97102e148104651616fd9593e`  
**Source-closure SHA-256:** `60ed6f2c7a9b049d510259df7204e391b5aba6910692a4c030acba6e64d9363f`

### Important distinction: structural preflight PASS is not dispatch eligibility

The source/support preflight still reports `disposition=PASS`, but now separately records `dispatch_eligibility=BLOCKED`. This is intentional: it means the read-only population, DGP-source and support checks pass; it does **not** mean all nine DEC-C10-106 §6 pre-dispatch conditions pass.

The final artifact records this gate register:

| §6 condition | Status | Outstanding evidence |
|---|---|---|
| 1. DGP source fidelity | `PASS` | None for the audited five population sizes |
| 2. Population and support | `PASS` | None for the audited five population sizes |
| 3. Statistical operating criteria | `PARTIAL` | Explicit operating-criteria/output audit, including coverage, type-I error, power/sign-recovery curves and separate candidate thresholds |
| 4. Scenario selection | `PARTIAL` | Exact role audit against DEC-C10-105, including alternative-path, co-intervention/interference, first-stage/support-failure and measurement-indeterminate challenges |
| 5. Replication and seeds | `PARTIAL` | Bind all nine migrated identities, the remaining identity schedule and seed-domain collision/accounting checks into the final source-bound audit |
| 6. Measurement | `PARTIAL` | Bind ideal-complete S3, t0=0/T*=3/K=3 and fail-closed unresolved/imperfect-S3 abstention tests |
| 7. Resource budget | `BLOCKED` | Optimized-source representative builder/runner benchmark and cumulative primary-plus-clean-replay projection |
| 8. Workflow identity | `PARTIAL` | Integrate migrated checkpoint recovery and historical budget continuity into the exact-commit workflow |
| 9. Read-only audit | `PARTIAL` | Final audit must bind the benchmark method, migration/recovery inputs, workflow blob, code and plan on one candidate commit |

The runner now calls `verify_calibration_dispatch_eligibility` before creating output directories or invoking any DGP/assignment work. The workflow's manual-dispatch path performs the same §6 check immediately after the read-only preflight. It therefore fails closed while any gate is not PASS. The guard is independent of the user's prior conditional calibration authorization; it enforces the decision's mandatory dispatch conditions.

The latest preflight artifact confirms `assignment_draws_generated=false` and `potential_outcomes_generated=false`. No calibration or pilot assignments were generated by this guard-hardening work.

### Exact benchmark recovery implications

The nine migrated identities occupy the following pilot cells, all at replicate `00000`:

- N=16: central reference and adverse controller
- N=64: central reference and adverse controller
- N=256: central reference and adverse controller
- N=744: central reference and adverse controller
- N=11,808: central reference

The current benchmark implementation is not yet compatible with this recovery state: it rejects nonzero `checkpoint.next_replicate`, assumes each pilot checkpoint has exactly one row, and starts a fresh budget ledger. It must not be dispatched unchanged.

A compatible benchmark, once all §6 gates pass, must preserve these nine rows and measure one **new** replicate in each of the ten pilot cells: replicate `00001` for the nine existing cells and `00000` for the missing N=11,808 adverse-controller cell. That would add ten unique records, bringing accounting to 19/7,400 and leaving 7,381. The benchmark report must count only the ten newly measured records as its pilot sample; the nine historical records are preserved recovery inputs, not new pilot measurements.

The migration manifest records the original cumulative ledger elapsed time as `3043.131721383` seconds, against the historical 9,900-second (165-minute) limit. A derivative ledger bound to the final target source/audit must preserve this elapsed time with provenance. The current migration artifact does not contain a runnable derivative ledger, and the current runner's new-ledger default would otherwise reset the budget. The resource projection must include this historical elapsed time, the benchmark run already consumed, the remaining primary continuation and the full clean replay. It must not silently reset or double-count these components.

### Next implementation sequence

1. Close the statistical-output and DEC-C10-105 scenario-role audits without generating assignments.
2. Bind and test the measurement contract, including fail-closed abstention for unresolved/imperfect S3.
3. Implement a one-to-one recovery adapter for the nine derivative checkpoints and a derivative cumulative ledger preserving the 3,043.131721383 historical seconds.
4. Correct benchmark pilot continuation and record accounting for the 9 existing + 10 new pilot identities.
5. Audit the full primary-plus-clean-replay resource projection against the remaining budget.
6. Re-run the exact-commit read-only audit. Dispatch remains blocked until all nine §6 conditions are PASS.

```text
guard_hardening_commit = d88321563ff70af7ad1e7b4ad2b03e86e9b541ba
read_only_preflight_run = 47029149579 (success)
structural_source_support_preflight = PASS
DEC_C10_106_section_6_dispatch_eligibility = BLOCKED
gate_1_dgp_source_fidelity = PASS
gate_2_population_support = PASS
gate_3_statistical_operating_criteria = PARTIAL
gate_4_scenario_selection = PARTIAL
gate_5_replication_and_seeds = PARTIAL
gate_6_measurement = PARTIAL
gate_7_resource_budget = BLOCKED
gate_8_workflow_identity = PARTIAL
gate_9_read_only_audit = PARTIAL
historical_identities_preserved = 9
new_assignments_or_outcomes_generated_by_guard_hardening = 0
calibration_dispatch = BLOCKED_PENDING_ALL_SECTION_6_GATES
confirmatory_execution = NOT_AUTHORIZED
```


## 3J. Statistical-output and scenario-role audit (read-only)

**Audit basis:** DEC-C10-105, DEC-C10-106 §§6.3–6.4, the exact 74-cell calibration design, the current scenario selector and the current runner summary contract at the branch head reviewed on 2026-12-03.

### §6.3 — Statistical operating criteria: PASS (output contract and read-only tests)

The current runner already emits, per scenario, the known synthetic truth, mean estimate bias, empirical interval coverage, positive- and negative-direction interval-exclusion rates, measurement-abstention rate, null-only type-I error rate and non-null sign-recovery rate. The estimator contract uses a two-sided 95% finite-sample Hoeffding interval. The frozen seven-point truth grid is `{-1/6, -1/9, -1/18, 0, 1/18, 1/9, 1/6}`; the population preflight reports the actual Hoeffding radius and the target-radius checks.

The runner now publishes an explicit, source-bound statistical output contract in the calibration manifest:

- `power_rate`: proportion of all assigned replicates whose two-sided 95% interval excludes zero in either direction when truth is non-null.
- `sign_recovery_rate`: proportion of all assigned replicates whose interval excludes zero in the direction of the non-null truth.
- `wrong_direction_interval_rate`: proportion with exclusion in the opposite direction, kept distinct from sign recovery.
- `type_i_error_rate`: two-sided rejection rate only when the synthetic truth is null.
- Coverage and all rejection/power/sign rates use all assigned replicates as denominator; a measurement abstention is a non-rejection and remains visible in the abstention rate.
- The manifest states the nominal 95% confidence/coverage reference and 5% null type-I reference. Actual Hoeffding radii and target-radius checks remain reported from the population preflight.
- Candidate thresholds are reported separately as `NOT_ACCEPTED`, with no minimum relevant effect and an empty candidate list. No threshold is inferred from the seven-point curve.

Four read-only contract tests cover positive truth, negative truth, null truth, measurement abstention and the unaccepted-threshold state. They passed in workflow run `47030783498` on commit `23305aa3ec1e07a4c32f5adc84120edc5a4b8e66`; the workflow's calibration job was skipped. The exact test and runner files are included in the preflight source-closure hash.

**Disposition:** `PASS` for the pre-dispatch statistical-output contract. This is not an empirical calibration result: no calibration curves, rates or operating characteristics have yet been generated.

### §6.4 — Scenario selection: PARTIAL; design-envelope reconciliation required

The exact current selector binds the 74 approved configurations as follows:

- At N=16: the 19 one-factor design-only sensitivity profiles, the 8 joint-boundary/interaction profiles, and the seven-point controller-error effect curve (34 configurations).
- At N=64, 256, 744 and 11,808: the three sample-size diagnostic profiles (central reference, no-attempt boundary and adverse-controller boundary), plus the seven-point effect curve (10 per population).

This matches the accepted 74-cell operational profile. It covers the central/null and adverse/no-first-stage/effect-curve roles that are represented in that selection.

However, DEC-C10-105 separately identifies challenge roles for an alternative/direct path, co-intervention, unresolved P_tau/U_G and imperfect S3. Those are not selected by the current 74-cell scenario selector. The reviewed component tests provide partial technical evidence: the estimator tests reject an alternative direct path as identified and force abstention for uncalibrated missing S3; the isolation tests fail closed for unresolved graph, transmission, route and shared-resource evidence. The reviewed tests do not establish a co-intervention challenge as part of the selected calibration scenario set. Component-level tests are not equivalent to calibration scenario inclusion.

This exposes a reconciliation question, not permission to enlarge the frozen batch: DEC-C10-106 §6.4 says to preserve these challenge cases, while the accepted operational profile fixes the batch at 74 configurations and its current selector does not include the separate challenge roles. Before marking §6.4 PASS, the project must decide—without changing the 7,400-record authorization—whether each challenge is to be satisfied by source-bound, assignment-free adversarial contract tests in the read-only pre-dispatch audit, or whether any challenge is intended to consume calibration cells and therefore requires an explicit design/authorization amendment. Do not silently add cells or assignments.

**Disposition:** `PARTIAL`; no additional scenario, assignment or outcome has been generated.

### Gate register consequence

- §6.3 is now `PASS` for the declared output contract and source-bound read-only tests; empirical operating-characteristic curves remain ungenerated until authorized calibration.
- §6.4 remains `PARTIAL` until the DEC-C10-105 challenge-role reconciliation is explicitly resolved and the required evidence is bound to the exact candidate workflow. The 74-cell/7,400-record scope is unchanged.
- Dispatch remains blocked by the independent fail-closed guard. This audit changed documentation only; it generated zero assignments and zero potential outcomes.

```text
statistical_output_audit = PASS_OUTPUT_CONTRACT_AND_TESTS
explicit_power_rate_field = IMPLEMENTED_AND_TESTED
directional_sign_recovery_rate = IMPLEMENTED
candidate_decision_thresholds = EXPLICITLY_NOT_ACCEPTED_AND_NOT_SPECIFIED
scenario_selector = 74_CELL_PROFILE_CONFIRMED
dec_c10_105_separate_challenge_roles = NOT_INCLUDED_IN_74_CELL_SELECTOR
co_intervention_calibration_or_contract_test = NOT_ESTABLISHED_IN_REVIEWED_TESTS
scenario_role_reconciliation = OPEN
assignment_draws_generated_by_this_audit = 0
potential_outcomes_generated_by_this_audit = 0
calibration_dispatch = BLOCKED
```

**Next operation:** resolve the DEC-C10-105 challenge-role treatment without expanding the authorized batch. §6.3 is closed at the output-contract level; §6.4 remains PARTIAL.


## 3K. Consolidated DEC-C10-106 §6.4 and §6.6 adversarial contract closure

**Candidate source:** this section is bound to the research-branch commit that adds the adversarial tests and includes their exact file hashes in the preflight source closure. No scenario cells or assignment records are added.

### Scenario envelope reconciliation

The previously open DEC-C10-105 challenge roles are treated as **assignment-free adversarial contract tests**, not as additional calibration configurations. This preserves the accepted 74-cell plan and 7,400-record ceiling:

- Positive, null/no-attempt and adverse-controller roles remain in the existing 74-cell selector.
- Alternative/direct trajectory path is tested end-to-end and must return `NOT_IDENTIFIED`.
- Co-intervention is tested by injecting a D2 transition whose trigger is inconsistent with the shared D2 potential; the attribution bridge must set `d2_invariant=false` and return `NOT_IDENTIFIED`.
- Unresolved P_tau must retain state `?`, produce no complete `T_acc`, and remain unresolved.
- Unresolved U_G/resource/transmission/route evidence is already covered by isolation tests; unresolved partition blocks roster/assignment entry.
- Imperfect or uncalibrated S3 is already covered by observed-S3 and interval-observation tests; it must return `MEASUREMENT_INDETERMINATE`, without a point estimate or absence-to-zero imputation.

These tests challenge the contract boundary. They are not selected calibration scenarios and do not estimate the frequency of these failure modes. The 74-cell selector remains unchanged.

**§6.4 disposition:** `PASS` for scenario-role coverage by source-bound, assignment-free contract tests. No expansion of the calibration batch.

### Measurement contract

The ideal-complete S3 primary regime remains an explicit synthetic measurement assumption, not empirical validation. The exact-commit tests cover observed assigned-arm S3, missing/uncalibrated S3 abstention and interval missingness under an uncalibrated model. No point estimate is permitted for an indeterminate measurement.

**§6.6 disposition:** `PASS` for the pre-dispatch measurement contract and fail-closed tests. This is not a measurement-quality result from empirical data.

### Remaining gates

- §6.5 replication/seeds remains `PARTIAL`: nine historical identities have been independently reconciled 9/9, but the complete identity schedule, source-bound seed/accounting audit and final migration rebinding to the final candidate commit are not yet integrated.
- §6.7 resource budget remains `BLOCKED`: no accepted representative optimized-source end-to-end benchmark and cumulative primary-plus-clean-replay projection exists. The historical ledger must retain 3,043.131721383 seconds; no reset is allowed.
- §6.8 workflow identity remains `PARTIAL`: migration/recovery and cumulative ledger continuity are not yet integrated into the exact-commit calibration workflow.
- §6.9 final read-only audit remains `PARTIAL`: it must bind the benchmark method, migration/recovery inputs, workflow and final source closure together.

**Execution boundary:** these changes add tests and audit declarations only. They generate zero assignment draws, zero potential outcomes and zero calibration observations. The independent dispatch guard remains fail-closed.

```text
gate_3_statistical_output_contract = PASS
gate_4_scenario_roles_assignment_free_contract_tests = PASS
gate_5_replication_seed_identity_audit = PARTIAL
gate_6_measurement_abstention_contract = PASS
gate_7_resource_budget = BLOCKED
gate_8_checkpoint_recovery_and_budget_continuity = PARTIAL
gate_9_final_source_bound_read_only_audit = PARTIAL
calibration_cells = 74_UNCHANGED
assignment_record_ceiling = 7400_UNCHANGED
new_assignments_generated = 0
potential_outcomes_generated = 0
calibration_dispatch = BLOCKED
```


## 3L. Consolidated exact-commit read-only validation

**Candidate commit:** `67aa636e0d1973c8dbd0cc0ea488f6deb034da07`  
**Calibration workflow run:** `47032855291` — `success`  
**Migration workflow run:** `47032855630` — `success` (migration execution job `skipped`)  
**Read-only preflight artifact:** `15684391416`  
**Artifact ZIP SHA-256:** `102126a2ebf9d3f4cd0181edaf94dcda61dff158c8afcee49b5481b533108fd8`  
**Preflight JSON SHA-256:** `efcd0c613556edf04018c634c8b9422f0af8c336fb7ab2098e5f45f0b193bfc3`  
**Preflight audit SHA-256:** `a728b50a26dc306c32f8257a286da5600bf79da0a1e10ac560876e1324672400`  
**Source-closure SHA-256:** `940e07b3e620f78aac39ce8d798c77198e0944c20f7889e7acb41ad81c4eb988`

The exact-commit read-only preflight completed with `disposition=PASS` and `dispatch_eligibility=BLOCKED`. Its gate register is:

| DEC-C10-106 §6 condition | Status |
|---|---|
| 1. DGP source fidelity | `PASS` |
| 2. Population and support | `PASS` |
| 3. Statistical operating criteria | `PASS` |
| 4. Scenario selection | `PASS` |
| 5. Replication and seeds | `PARTIAL` |
| 6. Measurement | `PASS` |
| 7. Resource budget | `BLOCKED` |
| 8. Workflow identity | `PARTIAL` |
| 9. Read-only audit | `PARTIAL` |

The exact candidate-commit read-only workflow ran **75 tests; all passed** (`47032855291`, 0.397 s). This includes the new D2 co-intervention challenge (attribution must be `NOT_IDENTIFIED`) and unresolved P_tau challenge (no binary coercion and no complete T_acc), as well as the existing alternative-path, unresolved U_G/interference, S3 abstention and interval-observation tests. The migration workflow's isolated source tests also passed. Its actual checkpoint-migration job was skipped, so no migration/rebinding was performed.

The preflight artifact independently confirms:

```text
disposition = PASS
dispatch_eligibility = BLOCKED
gate_1 = PASS
gate_2 = PASS
gate_3 = PASS
gate_4 = PASS
gate_5 = PARTIAL
gate_6 = PASS
gate_7 = BLOCKED
gate_8 = PARTIAL
gate_9 = PARTIAL
assignment_draws_generated = false
potential_outcomes_generated = false
confirmatory_execution_authorized = false
calibration_execution_job = SKIPPED
```

### Historical identity reconciliation retained

The successful non-executing migration `47024621462` remains the provenance source for the nine historical checkpoints. Its manifest verifies nine source checkpoints to nine derivative checkpoints, nine unique assignment identities and zero new assignments. The nine seed commitments were independently recomputed and match 9/9. Accounting remains 9 of 7,400 records, with 7,391 unique assignment records remaining. The historical cumulative budget elapsed remains 3,043.131721383 seconds and must be carried forward without reset.

This historical reconciliation does **not** close §6.5 by itself: the final candidate-commit source-bound identity audit and final non-executing migration/rebinding remain outstanding. Nor does it close §6.8: the migrated checkpoints and derivative cumulative budget ledger are not yet integrated into the calibration runner/workflow.

### Operational conclusion

Five gates are now closed at the pre-dispatch contract level (1, 2, 3, 4 and 6). The resource gate remains blocked, and the historical recovery/identity/final-audit gates remain partial. The 74-cell plan and 7,400-record ceiling are unchanged. No new assignment, potential outcome, calibration observation, or confirmatory execution was generated by this work.

**Next safe technical work:** integrate the nine-checkpoint recovery adapter and a source-bound derivative budget ledger that carries the historical 3,043.131721383 seconds; then design a compliant, non-dispatching resource benchmark and final audit. Calibration remains blocked until all nine §6 gates are PASS and the exact workflow is explicitly dispatched under the existing authorization.



## 3M. Historical cumulative budget-ledger derivation — implementation validated

**Implementation commit:** `216a0e8cac4cb65fe99bb9ef56d0d47b67bdfea1`  
**Migration workflow validation:** run `47033836339` — `success`; 9 isolated migration tests passed. The migration job itself was `skipped`.  
**Exact-commit read-only preflight:** run `47033836145` — `success`; 75 contract tests passed. The calibration job was `skipped`.  
**Preflight artifact:** `15685002855`  
**Artifact ZIP SHA-256:** `8db696ee70f30c35c6fd9a1754339c08146a8776276fc18fb4e1c14c799f40f8`  
**Preflight audit SHA-256:** `4402aa545aeafdec5b44feb186ab3630369d4a9f34fa2d811e2ddb72bc5f947e`  
**Source-closure SHA-256:** `3786ffafbf8cbf76c6d8d7fbd4dedec6d0c6d9f0e8775490d4cb9e1817fb0d9f`

### Implemented

The migration module now derives a distinct target-bound cumulative budget ledger from the immutable historical ledger. It preserves:

- historical elapsed time: `3043.131721383` seconds;
- historical maximum wall budget: `9900` seconds;
- the original root-seed commitment;
- historical run, commit, source-closure, audit and ledger-digest provenance.

Only the target `source_closure_sha256` and `audit_sha256` bindings are changed in the derivative ledger identity. The derivative ledger has its own canonical self-digest and is written beside the nine migrated checkpoints. The migration manifest binds its path, file digest, ledger digest, elapsed time, limit and historical ledger digest.

The runtime `RunBudgetLedger` now reads and preserves the derivative provenance when it updates cumulative elapsed time; a subsequent checkpoint save cannot silently strip the historical lineage.

Nine isolated tests passed, including:
- exact historical elapsed-time preservation and target binding;
- rejection of elapsed-time drift/reset;
- self-digest validation;
- preservation of provenance across a runtime ledger update;
- existing checkpoint and manifest tamper checks.

The exact-commit read-only preflight also passed, with 75/75 contract tests. Its gate register remains:

| DEC-C10-106 §6 condition | Status |
|---|---|
| 1. DGP source fidelity | `PASS` |
| 2. Population and support | `PASS` |
| 3. Statistical operating criteria | `PASS` |
| 4. Scenario selection | `PASS` |
| 5. Replication and seeds | `PARTIAL` |
| 6. Measurement | `PASS` |
| 7. Resource budget | `BLOCKED` |
| 8. Workflow identity | `PARTIAL` |
| 9. Read-only audit | `PARTIAL` |

### Explicit limits

This commit implements and tests ledger derivation; it does not yet create a new migration artifact or rebind the nine checkpoints to this candidate source closure. The existing migration artifact remains bound to its earlier target. A final non-executing migration/rebinding is still required after the recovery adapter and workflow are finalized.

No assignment draws, potential outcomes, observations or calibration records were generated. The migration job and calibration job were both skipped on push. Dispatch eligibility remains `BLOCKED`; the 74-cell plan, 7,400-record ceiling and nine historical identities are unchanged.

**Next operation:** implement the one-to-one recovery adapter that imports the migration manifest, nine derivative checkpoints and derivative budget ledger into the exact-commit primary/replay workflow. Keep ordinary same-commit benchmark resume validation distinct; do not enable the current assignment-generating benchmark path.


## 3N. Non-executing migration recovery adapter — implementation validated

**Adapter commit:** 6974dddb18dc99ca787e3d757e8c666be26f601b  
**Migration workflow push validation:** run 47034384928 — success; 11 isolated tests passed. Migration execution job: skipped.  
**Exact-commit read-only preflight:** run 47034385040 — success; 75 contract tests passed. Calibration execution job: skipped.  
**Preflight artifact:** 15684856969  
**Artifact ZIP SHA-256:** 048cf491345a444af4ff18fff5972f842b441529c4bfe4b2d877dc277625d514  
**Preflight audit SHA-256:** 3c01bf0612ea8dc60fb82dce643de243905ecf5dff3b469a945a9b83b0685e1a  
**Source-closure SHA-256:** 3786ffafbf8cbf76c6d8d7fbd4dedec6d0c6d9f0e8775490d4cb9e1817fb0d9f

### Adapter behavior

New module: 03_EXPERIMENTS/C10-S/harness/c10s_direct_zt_checkpoint_recovery.py.

The adapter is separate from the calibration runner and performs no experiment execution. It validates, before writing any recovery files:

- migration manifest schema, self-digest and externally supplied expected manifest digest;
- migration run ID, branch, exact commit and workflow path;
- exact target source-closure, audit, frozen plan and root-seed bindings;
- all-false migration side-effect flags and exact 9/7,391 accounting;
- exact nine derivative checkpoint paths, unique assignment identities, file hashes, checkpoint self-digests, target identity and unchanged row-payload digests;
- derivative budget-ledger file/self-digests, target identity, 9,900-second maximum and preserved 3,043.131721383-second historical elapsed time/provenance.

Only after all nine checkpoints and the ledger have passed validation does it copy them to the primary recovery paths. It refuses path traversal, destination collisions and overwriting existing recovery data. Its result report explicitly records zero new assignments, potential outcomes and observations.

The isolated test suite now has 11 passing tests, including a complete synthetic nine-checkpoint import and ledger import. The first adapter fixture exposed an escaped-newline serialization error; the fixture was corrected and the final exact-commit run passed. No migration artifact was regenerated or dispatched.

### Current gate state

The exact-commit preflight remains structurally PASS, with dispatch eligibility BLOCKED:

| DEC-C10-106 §6 condition | Status |
|---|---|
| 1. DGP source fidelity | PASS |
| 2. Population and support | PASS |
| 3. Statistical operating criteria | PASS |
| 4. Scenario selection | PASS |
| 5. Replication and seeds | PARTIAL |
| 6. Measurement | PASS |
| 7. Resource budget | BLOCKED |
| 8. Workflow identity | PARTIAL |
| 9. Read-only audit | PARTIAL |

The adapter is validated in isolation but is not yet wired into the calibration workflow. The calibration runner's benchmark continuation still rejects the nine existing replicate-00000 checkpoints, and the benchmark accounting still needs the 9 historical + 10 new pilot identity model. Those are the next implementation tasks; they must remain separate from any dispatch.

recovery_adapter = IMPLEMENTED_AND_UNIT_TESTED
recovery_adapter_tests = 11/11_PASS
derivative_budget_ledger = IMPLEMENTED_AND_UNIT_TESTED
migration_dispatch = SKIPPED
calibration_dispatch = SKIPPED
historical_records = 9_OF_7400
remaining_before_new_pilot_records = 7391
dispatch_eligibility = BLOCKED

**Next operation:** integrate the adapter into the research-branch calibration workflow and update benchmark continuation/accounting so that it preserves the nine recovered rows and, only after all §6 gates are PASS and the existing explicit authorization is dispatched, adds ten distinct pilot identities. Do not execute that benchmark while the resource-gate circularity remains unresolved.


## 3O. Recovery workflow integration and cumulative pilot accounting — implementation validated

**Integrated candidate commit:** 156509a4937fb392b0305863076023f20b0e3009  
**Migration workflow validation:** run 47035732154 — success; 11/11 isolated migration/recovery tests passed. Migration execution job: skipped.  
**Exact-commit read-only preflight:** run 47035731916 — success; 90/90 read-only contract tests passed. Calibration execution job: skipped.  
**Preflight artifact:** 15684808447  
**Artifact ZIP SHA-256:** 01f3299038e8b8ee887794da3adfd2e04ddb4664e8e34702f94bb210725b8b0b  
**Preflight audit SHA-256:** e818c9323c5c44f61df9a07a9409fd66b9c5491422fdfa553e1a0cb8aad6e794  
**Source-closure SHA-256:** 26e42b799dbbe87b00a1a35388bf0ebf220fe57588cc572f8821fb39b1c3444c

### Integrated workflow behavior

The research-branch calibration workflow now has separate, explicit inputs for the benchmark-stage migration run ID and the expected migration-manifest digest. Before any pilot runner invocation, it:

1. downloads the named migration artifact from the supplied run;
2. verifies that the migration workflow completed successfully on the same research branch and exact source commit;
3. imports the migration artifact through the fail-closed adapter, binding the manifest to the current preflight source-closure and audit digests;
4. restores exactly nine checkpoints and the cumulative ledger to the primary recovery paths;
5. retains the recovery-import report with the resumable checkpoint artifact.

The complete stage remains a separate same-commit resume from a prior benchmark run. It does not silently reuse the migration run as a benchmark run.

The preflight source closure now includes the migration module, recovery adapter and their contract tests. The calibration workflow's source materialization, compilation and read-only tests include the same recovery components.

### Corrected pilot continuation and resource accounting

The runner no longer assumes a fresh benchmark checkpoint. Its benchmark continuation contract allows only:
- the nine migrated cells with one existing historical replicate (00000), from which it adds replicate 00001;
- the one missing N=11,808 adverse-controller cell, where it adds replicate 00000.

It rejects checkpoints with more than one historical row, completed pilot checkpoints, duplicate or absent new measurements. The benchmark report counts only the ten newly measured records as pilot records, while retaining the nine historical records in the authorized total.

The resource projection now includes:
- 3,043.131721383 seconds of historical cumulative elapsed time, carried by the derivative ledger;
- the measured benchmark run time, also accumulated in that ledger;
- 7,381 remaining primary records after the nine historical + ten new pilot identities;
- a full 7,400-record clean replay;
- primary/replay builder and scenario-setup costs, a conservative per-replicate upper bound, safety factor and overhead reserve.

The resulting accounting is fixed at 19 unique records counted after the pilot and 7,381 unique records remaining in the primary batch. The replay is a separate full execution and does not increase the unique-record ceiling.

The exact-commit read-only suite includes the recovery adapter tests and new resume/projection contracts. It passed 90/90 tests. The migration-only suite passed 11/11 tests. No assignment draws, potential outcomes, observations or calibration records were generated by these push validations.

### Remaining authorization and resource-gate issue

The nine-gate dispatch guard remains intact. Current status:

| DEC-C10-106 §6 condition | Status |
|---|---|
| 1. DGP source fidelity | PASS |
| 2. Population and support | PASS |
| 3. Statistical operating criteria | PASS |
| 4. Scenario selection | PASS |
| 5. Replication and seeds | PARTIAL |
| 6. Measurement | PASS |
| 7. Resource budget | BLOCKED |
| 8. Workflow identity | PARTIAL |
| 9. Read-only audit | PARTIAL |

**No migration artifact has been regenerated for this final integrated candidate.** The next migration must be a non-executing rebind on the final source commit, preserving the same nine identities and the historical ledger. It must not be dispatched until the candidate source is frozen.

The benchmark stage remains blocked because §6.7 has no accepted optimized-source end-to-end resource benchmark, while the dispatch guard requires all nine gates to be PASS before that assignment-generating benchmark can run. This circularity is not bypassed by the new workflow. It requires a separately justified, non-assignment resource measurement that satisfies §6.7, or an explicit governance amendment defining a narrowly scoped benchmark authorization. Neither has been executed or assumed here.

```text
recovery_adapter = INTEGRATED_AND_TESTED
migration_tests = 11/11_PASS
read_only_contract_tests = 90/90_PASS
historical_records = 9
new_pilot_records = 10 (NOT GENERATED)
records_counted_after_pilot = 19 (PROJECTED ACCOUNTING ONLY)
remaining_primary_records = 7381 (PROJECTED)
clean_replay_records = 7400 (PROJECTED)
migration_rebind_for_final_commit = PENDING
resource_gate = BLOCKED
dispatch_eligibility = BLOCKED
```

**Next operation:** resolve the §6.7 circularity without weakening the nine-gate guard: specify and test a resource-only benchmark whose permitted side effects are explicit, or amend DEC-C10-106/107 with a bounded benchmark-only authorization before any such run.


## 3P. Resource-only benchmark — approved boundary implemented; execution pending

**Implementation commit:** 1db481c50e8534e658ffec885f9d23e7a6ef4dfc  
**Workflow:** `.github/workflows/c10-s-direct-zt-resource-benchmark.yml`  
**Contract validation run:** 47037704892 — SUCCESS  
**Contract tests:** 4/4 PASS  
**Calibration dispatch workflow:** unchanged; no dispatch authorization is inferred.

### Approved measurement boundary

The resource-only benchmark is deliberately independent of the calibration runner and does not invoke it. It builds the native synthetic population for each authorized population size and measures two representative scenario cells per size:

- `DIRECT-ZT-CENTRAL-REFERENCE`
- `DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER`

For each of the ten cells it measures population construction, scenario catalog construction, the paired potential-chain computation in memory, ideal-complete S3 monitor construction and statistical preflight. It retains only timing, cluster/support diagnostics and peak process RSS in the aggregate resource report. The potential-chain objects are discarded without serialization.

The code does not import or call assignment materialization or observed-arm estimation. It does not create assignment identities, assignment draws, observed-arm records, calibration replicate rows, checkpoints or a calibration budget ledger. Its only persistent output is one aggregate resource-measurement JSON report retained as a workflow artifact.

This boundary follows DEC-C10-107 §4: it is a non-assignment technical measurement and does not create calibration assignment/outcome records. The separate manual-dispatch workflow requires `confirm_resource_benchmark=true` and an exact `expected_source_commit`; the calibration dispatch guard is not relaxed.

### Validation and remaining limitation

The push-triggered validation ran the four resource-only contract tests successfully. It did not execute the ten-cell benchmark; the benchmark step was correctly skipped on the push event.

Even after the resource-only run, its measured scope cannot by itself establish the full 7,400-record wall-time projection. In particular, assignment materialization, observed-arm estimation and per-record checkpoint/ledger costs are intentionally excluded by the approved boundary. They must not be assigned zero cost or silently imputed from the setup timings.

Therefore:
- implementation: **PASS**;
- side-effect contract tests: **4/4 PASS**;
- ten-cell resource measurement: **PENDING**;
- full-run resource projection / DEC-C10-106 §6.7: **BLOCKED pending sufficient evidence**;
- dispatch eligibility: **BLOCKED**.

```text
resource_only_benchmark_implemented = true
resource_only_contract_tests = 4/4_PASS
resource_only_execution = PENDING
assignment_draws_generated = false
observed_arm_records_generated = false
calibration_records_generated = false
full_7400_record_projection = NOT_ESTABLISHED
DEC_C10_106_6_7 = BLOCKED
calibration_dispatch_eligibility = BLOCKED
```
