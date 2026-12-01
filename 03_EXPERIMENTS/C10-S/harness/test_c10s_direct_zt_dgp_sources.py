from dataclasses import dataclass, replace
from datetime import datetime, timezone
import unittest

from c10s_synthetic_components import ContractError, SyntheticWorldBuilder
from theta_a_calibration_dgp import ThetaACalibrationDGPFactory
from c10s_direct_zt_pipeline import (
    PTAU_BASELINE_CONDITION_IDS, DirectZTDesignContract,
    evaluate_direct_zt_accessibility_pair,
)
from c10s_direct_zt_dgp_sources import (
    DirectZTConditionSource, DirectZTUnitBaselineSource,
    DirectZTResourceSource, DirectZTOpportunitySource,
    DirectZTTransmissionSource, DirectZTSourceCoverage,
    DirectZTSourceConfiguration, materialize_direct_zt_sources,
    build_direct_zt_cluster_roster, direct_zt_generator_dependency_fingerprint,
)


@dataclass(frozen=True)
class QX:
    history_ref: str
    x_ref: str
    h0_ref: str
    c_c_ref: str
    mass: float


@dataclass(frozen=True)
class BaselineAnchor:
    unit_id: str
    baseline_history_ref: str


@dataclass(frozen=True)
class Unit:
    unit_id: str
    x_ref: str
    h0_ref: str
    c_c_ref: str
    x: tuple[float, ...]
    h0: str
    c_c: tuple[bool, ...]
    d2_baseline: BaselineAnchor


class World:
    world_id = "WORLD-1"
    world_version = "001"
    dgp_id = "DGP-1"
    dgp_version = "001"
    roster_sha256 = "a" * 64
    units = (
        Unit("U1", "X1", "H01", "CC1", (0.1,), "H0", (True,), BaselineAnchor("U1", "H1")),
        Unit("U2", "X2", "H02", "CC2", (0.2,), "H0", (True,), BaselineAnchor("U2", "H2")),
        Unit("U3", "X3", "H03", "CC3", (0.3,), "H0", (True,), BaselineAnchor("U3", "H3")),
    )
    q_x = (
        QX("H1", "X1", "H01", "CC1", 0.4),
        QX("H2", "X2", "H02", "CC2", 0.3),
        QX("H3", "X3", "H03", "CC3", 0.3),
    )


class DirectZTDGPSourceTests(unittest.TestCase):
    def unit_source(self, unit_id):
        conditions = tuple(DirectZTConditionSource(
            condition_id=condition_id, state=1,
            source_ref=f"SOURCE:{unit_id}:{condition_id}",
            source_sha256=(str((index % 9) + 1) * 64),
            evidence_version="001", evaluated_at="2026-01-01T00:00:00Z",
        ) for index, condition_id in enumerate(PTAU_BASELINE_CONDITION_IDS))
        return DirectZTUnitBaselineSource(
            service_unit_id=unit_id, target_system_id="TARGET:SHARED",
            package_id="PKG-FOCAL-v1", package_version="1",
            baseline_snapshot_id="BASELINE-1",
            baseline_snapshot_at="2026-01-01T00:00:01Z",
            conditions=conditions,
        )

    def config(self, *, coverage=None, transmissions=(), resources=(), opportunities=None):
        if coverage is None:
            dependency_ref, dependency_sha = direct_zt_generator_dependency_fingerprint()
            coverage = DirectZTSourceCoverage(
                "COMPLETE", "COMPLETE", "COMPLETE", "COMPLETE", "COMPLETE", "COMPLETE",
                dependency_ref, dependency_sha,
            )
        if opportunities is None:
            opportunities = (
                DirectZTOpportunitySource("OPP-A", ("U1", "U2"), "2025-12-01T00:00:00Z",
                                          "EVIDENCE:OPP-A", "1" * 64),
                DirectZTOpportunitySource("OPP-B", ("U3",), "2025-12-01T00:00:00Z",
                                          "EVIDENCE:OPP-B", "2" * 64),
            )
        return DirectZTSourceConfiguration(
            design_id="DIRECT-ZT-001", design_version="001", universe_version="U-TAU-001",
            dgp_id="DIRECT-ZT-DGP-001", dgp_version="001",
            source_world_dgp_id="DGP-1", source_world_dgp_version="001",
            declared_at="2025-12-01T00:00:00Z",
            randomization_at="2026-01-02T00:00:00Z",
            interference_window_start="2026-01-03T00:00:00Z",
            interference_window_end="2026-01-04T00:00:00Z",
            unit_sources=tuple(self.unit_source(unit) for unit in ("U1", "U2", "U3")),
            opportunities=opportunities, resources=resources,
            transmissions=transmissions, routes=(), coverage=coverage,
        )


    def test_dependency_fingerprint_covers_the_integrated_direct_zt_pipeline(self):
        ref, fingerprint = direct_zt_generator_dependency_fingerprint()
        self.assertEqual(
            ref, "python-source:TGCV-C10S-DIRECT-ZT-FULL-PIPELINE-DEPENDENCIES-v2",
        )
        self.assertEqual(len(fingerprint), 64)
        self.assertEqual(fingerprint, direct_zt_generator_dependency_fingerprint()[1])

    def test_world_bound_graph_and_partition_are_generated_from_explicit_sources(self):
        result = materialize_direct_zt_sources(World(), self.config())
        self.assertEqual(result.world_roster_sha256, World.roster_sha256)
        self.assertEqual(result.partition.status, "DGP_GRAPH_PARTITION_DERIVED")
        self.assertEqual(
            tuple(cluster.member_service_unit_ids for cluster in result.partition.clusters),
            (("U1", "U2"), ("U3",)),
        )
        self.assertEqual(len(result.baseline_sources), 3)
        self.assertEqual(len(result.baseline_sources[0].conditions), 6)

    def test_unknown_transmission_fails_closed(self):
        edge = DirectZTTransmissionSource(
            "TX-1", "UNIT::U1", "UNIT::U3", "TRANSMITS_STATE",
            None, "2026-01-03T00:00:00Z", "2026-01-04T00:00:00Z",
        )
        with self.assertRaisesRegex(ContractError, "partition is unresolved"):
            materialize_direct_zt_sources(World(), self.config(transmissions=(edge,)))

    def test_incomplete_dependency_coverage_fails_closed(self):
        coverage = DirectZTSourceCoverage(
            "COMPLETE", "COMPLETE", "PARTIAL", "COMPLETE", "COMPLETE", "COMPLETE",
            *direct_zt_generator_dependency_fingerprint(),
        )
        with self.assertRaisesRegex(ContractError, "partition is unresolved"):
            materialize_direct_zt_sources(World(), self.config(coverage=coverage))

    def test_opportunity_created_after_baseline_is_rejected(self):
        opportunities = (
            DirectZTOpportunitySource("OPP-A", ("U1", "U2"), "2026-01-01T00:00:02Z",
                                      "EVIDENCE:OPP-A", "1" * 64),
            DirectZTOpportunitySource("OPP-B", ("U3",), "2025-12-01T00:00:00Z",
                                      "EVIDENCE:OPP-B", "2" * 64),
        )
        with self.assertRaisesRegex(ContractError, "pre-exist"):
            materialize_direct_zt_sources(World(), self.config(opportunities=opportunities))


    def test_authenticated_roster_is_built_from_exact_graph_partition(self):
        world = World()
        materialization = materialize_direct_zt_sources(world, self.config())
        result = build_direct_zt_cluster_roster(
            world, materialization,
            issuer_id="C10S-DGP-TEST-ISSUER",
            issuer_hmac_key=b"direct-z-t-test-key-not-for-production-2026",
            issued_at="2025-12-01T00:00:00Z",
            valid_until="2027-12-01T00:00:00Z",
            as_of=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
        self.assertEqual(result.roster.cross_cluster_isolation_status, "ESTABLISHED")
        self.assertEqual(len(result.roster.clusters), 2)
        self.assertEqual(
            result.verification_report.status,
            "DGP_GRAPH_PARTITION_AND_SIGNED_DECLARATIONS_MATCHED",
        )
        self.assertEqual(result.roster.service_unit_ids, ("U1", "U2", "U3"))


    def test_materialized_k1_k6_and_paired_k7_feed_the_existing_p_tau_evaluator(self):
        world = World()
        materialization = materialize_direct_zt_sources(world, self.config())
        built = build_direct_zt_cluster_roster(
            world, materialization,
            issuer_id="C10S-DGP-TEST-ISSUER",
            issuer_hmac_key=b"direct-z-t-test-key-not-for-production-2026",
            issued_at="2025-12-01T00:00:00Z",
            valid_until="2027-12-01T00:00:00Z",
            as_of=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
        cluster = built.roster.clusters[0]
        design = DirectZTDesignContract(
            "DIRECT-ZT-001", "001", "U-TAU-001",
            ("TAU-FOCAL",), PTAU_BASELINE_CONDITION_IDS,
        )
        pair = evaluate_direct_zt_accessibility_pair(
            design,
            cluster_roster=built.roster,
            interference_cluster_id=cluster.interference_cluster_id,
            invariant_k1_k6_evidence=materialization.k1_k6_for_cluster(cluster.opportunity_id),
            k7_evidence_z_t0={"TAU-FOCAL": built.k7_by_cluster_arm[(cluster.interference_cluster_id, 0)]},
            k7_evidence_z_t1={"TAU-FOCAL": built.k7_by_cluster_arm[(cluster.interference_cluster_id, 1)]},
        )
        self.assertEqual(pair.z_t0.predicate_results[0].predicate_state, 0)
        self.assertEqual(pair.z_t1.predicate_results[0].predicate_state, 1)


    def test_source_layer_binds_a_validated_synthetic_world_bundle_without_mapping_d2_fields(self):
        fixture = ThetaACalibrationDGPFactory().build_fixture("positive", n_units=3)
        world = SyntheticWorldBuilder().generate(
            fixture["world_config"], fixture["d2_config"],
        )
        unit_ids = tuple(sorted(unit.unit_id for unit in world.units))
        dependency_ref, dependency_sha = direct_zt_generator_dependency_fingerprint()
        config = DirectZTSourceConfiguration(
            design_id="DIRECT-ZT-REAL-WORLD-BINDING-TEST",
            design_version="001", universe_version="U-TAU-001",
            dgp_id="C10S-DIRECT-ZT-DGP-001", dgp_version="001",
            source_world_dgp_id=world.dgp_id, source_world_dgp_version=world.dgp_version,
            declared_at="2025-12-01T00:00:00Z",
            randomization_at="2026-01-02T00:00:00Z",
            interference_window_start="2026-01-03T00:00:00Z",
            interference_window_end="2026-01-04T00:00:00Z",
            unit_sources=tuple(self.unit_source(unit_id) for unit_id in unit_ids),
            opportunities=(
                DirectZTOpportunitySource(
                    "OPP-A", unit_ids[:2], "2025-12-01T00:00:00Z",
                    "EVIDENCE:OPP-A", "1" * 64,
                ),
                DirectZTOpportunitySource(
                    "OPP-B", unit_ids[2:], "2025-12-01T00:00:00Z",
                    "EVIDENCE:OPP-B", "2" * 64,
                ),
            ),
            resources=(), transmissions=(), routes=(),
            coverage=DirectZTSourceCoverage(
                "COMPLETE", "COMPLETE", "COMPLETE", "COMPLETE", "COMPLETE", "COMPLETE",
                dependency_ref, dependency_sha,
            ),
        )
        result = materialize_direct_zt_sources(world, config)
        self.assertEqual(result.world_roster_sha256, world.roster_sha256)
        self.assertEqual(result.world_id, world.world_id)
        self.assertEqual(result.q_x_support_sha256, result.graph.q_x_support_sha256)
        self.assertEqual(result.partition.status, "DGP_GRAPH_PARTITION_DERIVED")
        self.assertEqual(len(result.baseline_sources), len(world.units))


    def test_cluster_k1_k6_disagreement_is_rejected_instead_of_collapsed(self):
        config = self.config()
        second = config.unit_sources[1]
        altered_conditions = (
            replace(second.conditions[0], state=0),
        ) + second.conditions[1:]
        altered_second = replace(second, conditions=altered_conditions)
        altered_config = replace(
            config,
            unit_sources=(config.unit_sources[0], altered_second, config.unit_sources[2]),
        )
        with self.assertRaisesRegex(ContractError, "identical K1-K6 truth states"):
            materialize_direct_zt_sources(World(), altered_config)

    def test_source_materialization_fingerprint_detects_tampering(self):
        world = World()
        result = materialize_direct_zt_sources(world, self.config())
        tampered = replace(result, source_configuration_sha256="0" * 64)
        with self.assertRaisesRegex(ContractError, "fingerprint does not match"):
            tampered.validate(world)

    def test_k1_k6_must_cover_exactly_six_invariant_leaves(self):
        bad = self.unit_source("U1")
        malformed = DirectZTUnitBaselineSource(
            bad.service_unit_id, bad.target_system_id, bad.package_id, bad.package_version,
            bad.baseline_snapshot_id, bad.baseline_snapshot_at, bad.conditions[:-1],
        )
        config = self.config()
        config = DirectZTSourceConfiguration(
            config.design_id, config.design_version, config.universe_version,
            config.dgp_id, config.dgp_version,
            config.source_world_dgp_id, config.source_world_dgp_version,
            config.declared_at, config.randomization_at, config.interference_window_start,
            config.interference_window_end, (malformed,) + config.unit_sources[1:],
            config.opportunities, config.resources, config.transmissions, config.routes, config.coverage,
        )
        with self.assertRaisesRegex(ContractError, "exactly once in canonical order"):
            materialize_direct_zt_sources(World(), config)


if __name__ == "__main__":
    unittest.main()
