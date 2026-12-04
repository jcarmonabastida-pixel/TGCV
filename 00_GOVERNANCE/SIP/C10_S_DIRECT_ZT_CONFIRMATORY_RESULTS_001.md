# C10-S Direct Z_T — confirmatory results 001
Date: 2026-12-04
Status: EXECUTION COMPLETE / SCIENTIFIC EVALUATION RECORDED / C10 OPEN

## Provenance and audit
Run 47239499158, attempt 1, source 9c17fcf6b45102764e83d64aa357b1bb43c9c947, accepted decision commit ac0718f6a5bacd0f0e00d11e7c6e6a6520aa0374. Artifact 15815775141, ZIP SHA256 d5b22c626663190a58c46376cb5d1a699c6908ec203424870c1a0c2f4ca56e2f independently recomputed. 3606 files, 1800 unique primary identities, 1800/1800 byte-identical paired records, identical evaluator files, matching phase provenance. All 1800 primary observations flagged identified and measurement_complete. 200 observations and 20 worlds per cell. Workflow success, elapsed 5h23m. Exact replay digest reported by runner: 2658797494dd0fbf52ad78ed7675baa6f9a562d092bf445feafc5211b728db57. No new scientific execution performed.

## Prespecified finite-bank analysis
Arithmetic means of primary estimates, conditional simultaneous radius 0.0355784882 as specified in C10_S_DIRECT_ZT_CONFIRMATORY_PROTOCOL_DRAFT_001.md; contrasts use twice radius. No replay pooling, no missingness imputation, no equivalence margin. Values below in effect units (multiply by 100 for percentage points).

| Cell | Estimate | Lower | Upper | Evaluator truth mean |
|---|---:|---:|---:|---:|
| P1-F | .176013 | .140434 | .211591 | .166667 |
| P1-L | -.003978 | -.039557 | .031600 | 0 |
| P1-A | -.168145 | -.203724 | -.132567 | -.166667 |
| P2-L | .005161 | -.030417 | .040740 | 0 |
| P3-F | .080860 | .045282 | .116439 | .077935 |
| P3-L | .009131 | -.026448 | .044709 | .007303 |
| P3-A | -.097581 | -.133159 | -.062002 | -.098208 |
| P4-F | .049462 | .013884 | .085041 | .042137 |
| P4-L | .000820 | -.034759 | .036398 | .002711 |

| Contrast | Estimate | Lower | Upper |
|---|---:|---:|---:|
| REFERENCE_ATTEMPT | .179991 | .108834 | .251148 |
| REFERENCE_ADVERSE | .344158 | .273001 | .415315 |
| STRUCTURAL_REACH | .170851 | .099694 | .242008 |
| ALTERNATIVE_EXECUTION | .071729 | .000572 | .142886 |
| ALTERNATIVE_ADVERSE | .178441 | .107284 | .249598 |
| OPERATIONAL_RESTRICTION | .048642 | -.022515 | .119799 |

## Disposition
H1 supported within favorable synthetic reference conditional on implemented identification contract. H2 partially supported: five directional contrasts, operational contrast inconclusive, alternative execution marginal. H3 is deterministic contract evidence from technical preflight, not a statistical discovery in these records. Positive effects in P1-F/P3-F/P4-F; adverse in P1-A/P3-A; remaining directions uncertain. Evaluator structural zero for P1-L and P2-L is distinct from statistical equivalence; P3-L/P4-L have nonzero truth means. All nine cell intervals contain evaluator truth means. No isolated mechanism attribution from cross-profile differences alone, no superpopulation or material-system inference, no general Value claim beyond V_CONT. 

## Limitations and remaining audit
This read-only inspection independently checks ZIP integrity, paired record equality, counts and reported identification flags, and recomputes cell/contrast estimates. It does not independently reconstruct potential outcomes, verify every seed commitment against source, or rederive the conditional concentration bound from implementation. World-specific diagnostics are retained in the evaluator artifact; detailed heterogeneity review remains pending. H3 controls are not scientific assignments. The earlier live log visibility anomaly resolved at completion; no evidence of missing records. Preserve artifact before expiry 2027-03-04. No automatic claim promotion or C10 closure. The accepted authorization is consumed and must not be reused.
