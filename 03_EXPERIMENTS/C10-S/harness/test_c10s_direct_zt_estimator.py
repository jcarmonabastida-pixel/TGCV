"""Unit tests for the observed-data direct-Z_T HT accumulator."""
from __future__ import annotations

import unittest

from c10s_synthetic_components import ContractError
from c10s_direct_zt_pipeline import DirectZTClusterAssignment
from c10s_direct_zt_estimator import (
    DirectZTObservedClusterContribution,
    estimate_direct_zt_theta_t_ht,
)


class DirectZTObservedEstimatorTests(unittest.TestCase):
    def assignment(self, cluster, z_t, members):
        return DirectZTClusterAssignment(
            "DIRECT-ZT-001", "001", "REP-1", cluster, tuple(members),
            z_t, 0.5, "STRATUM-1", ("a" if cluster == "C1" else "b") * 64,
        )

    def test_ht_uses_preweighted_observed_cluster_mass(self):
        records = (
            DirectZTObservedClusterContribution(
                self.assignment("C1", 1, ("U1", "U2")),
                0.38, "QX-WEIGHTER#C1", "OBS#C1",
            ),
            DirectZTObservedClusterContribution(
                self.assignment("C2", 0, ("U3",)),
                0.20, "QX-WEIGHTER#C2", "OBS#C2",
            ),
        )
        result = estimate_direct_zt_theta_t_ht(records)
        self.assertAlmostEqual(result.theta_t_hat, 0.36)
        self.assertEqual(result.cluster_count, 2)
        self.assertEqual(result.service_unit_count, 3)
        self.assertEqual(
            result.input_boundary,
            "OBSERVED_CLUSTER_ASSIGNMENT_PLUS_RESTRICTED_QX_WEIGHTED_OUTCOME_MASS",
        )
        self.assertEqual(
            result.variance_status,
            "NOT_SPECIFIED_PENDING_FROZEN_CLUSTER_DESIGN",
        )

    def test_duplicate_interference_cluster_is_rejected(self):
        first = DirectZTObservedClusterContribution(
            self.assignment("C1", 1, ("U1",)), 0.2, "W1", "O1",
        )
        second = DirectZTObservedClusterContribution(
            self.assignment("C1", 0, ("U2",)), 0.1, "W2", "O2",
        )
        with self.assertRaises(ContractError):
            estimate_direct_zt_theta_t_ht((first, second))

    def test_invalid_assignment_probability_is_rejected(self):
        with self.assertRaises(ContractError):
            DirectZTClusterAssignment(
                "DIRECT-ZT-001", "001", "REP-1", "C1", ("U1",),
                1, 0.0, "STRATUM-1", "c" * 64,
            ).validate()


if __name__ == "__main__":
    unittest.main()
