# C10-S Direct Z_T — scientific opinion 001
2026-12-04 | Proposed scientific disposition; C10 OPEN pending governance review.
Basis: frozen protocol, accepted authorization ac0718f, run 47239499158, artifact 15815775141, results af74fe3. No new experimental execution.

## Independent read-only checks
ZIP SHA256 d5b22c626663190a58c46376cb5d1a699c6908ec203424870c1a0c2f4ca56e2f; technical audit SHA256 1773949d55dfa58924656bfdad0bd35a8a1e5668e6e8dd28e081d7260fc54293. Recomputed HMAC-SHA256 domain-separated commitments from frozen inventory/provenance source: 180 WORLD, 1800 R_ASSIGN, 1800 S3; 3780 distinct commitments; canonical inventory digest 0c99d2f52e7fd375a8feec2d6dad95587fda26a31bac090ae8699d1548d0269c matches pins. Root and issuer commitments match. All 1800 primary identities, assignment commitments, evaluator parameterization hashes and individual/package records match; all 1800 replay records byte-identical. This verifies commitments, not independent regeneration of potential outcomes or S3 observations.

## Conditional inference review
Frozen estimator bounds each independent cluster HT contribution by [-2q_c,2q_c] for Bernoulli(0.5), bounded outcome [0,1], fixed q_X. Sum of squared widths =16 sum q_c^2. Statistical preflight computes effective cluster count 1/sum q_c^2 and radius sqrt(8 log(40)/C_eff). With 186 equal-mass clusters this is 0.3983233384. For 200 independent assignments conditional on fixed worlds, equal-weight mean and Bonferroni across nine cells: radius sqrt(8 log(360)/(186*200))=0.03557848821925653; conservative contrast radius twice this. Source aggregation implements this formula using actual per-draw radii. Coverage conditional on independent cluster assignments, interference isolation, fixed weights and ideal complete S3; not a world-superpopulation confidence interval. Raw cluster masses and potential outcomes are not retained in the compact artifact, so their realized validity relies on frozen runtime gates, not independent reconstruction.

## World-level descriptive diagnostics
Ranges of world means in effect units; sign recovery per assignment (excluding zero-truth worlds), RMSE against evaluator truth.
| Cell | Min | Max | SD | Sign recovery | RMSE |
|---|---:|---:|---:|---:|---:|
| P1-F | .125269 | .235663 | .028547 | .975 | .083698 |
| P1-L | -.038710 | .036559 | .021218 | NA | .068396 |
| P1-A | -.211470 | -.129928 | .020442 | 1 | .057526 |
| P2-L | -.027957 | .054839 | .023954 | NA | .075499 |
| P3-F | .002688 | .137993 | .029322 | .86 | .078594 |
| P3-L | -.029749 | .043996 | .018429 | .55 | .070282 |
| P3-A | -.150179 | -.032079 | .026906 | .93 | .067378 |
| P4-F | .022760 | .076792 | .016514 | .715 | .078445 |
| P4-L | -.051792 | .044624 | .024968 | .526316 | .070842 |
All 20 world means in each of five directionally resolved cells have matching direction. P1-F/A truth constant +/-1/6 by construction; P1-L/P2-L truth exactly zero. P3-F truth range .064068–.091398; P3-L .002240–.012545; P3-A -.104839–-.085125; P4-F .031362–.049283; P4-L 0–.007168 (one zero world). World means combine assignment noise and true heterogeneity; not independent inferential claims.

## Opinion
H1 supported in favorable reference synthetic bank (estimate .176013, simultaneous interval [.140434,.211591]); this is recovery of a stipulated mechanism, not discovery of an unknown material-system law. H2 partially supported: five of six prespecified contrasts directional, operational restriction inconclusive; alternative execution lower bound .000572 is marginal. Cross-profile contrasts are not automatically isolated mechanism effects. H3 supported as deterministic contract behavior only, not a statistical discovery. Positive and adverse effects on V_CONT demonstrate conditional contribution within the implemented synthetic chain, not a general guarantee of Value. Null truth and uncertain statistical direction are distinct. No practical equivalence, superpopulation, external validity or claim promotion. Recommend acceptance of this confirmatory evidence within its bounded scope; no rerun required for this opinion. C10 remains OPEN; separate governance disposition required. Preserve original ZIP before expiry; permanent archive not yet verified. No changes to accepted authorization or frozen candidate.
