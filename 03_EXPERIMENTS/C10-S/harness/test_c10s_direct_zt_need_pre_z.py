from __future__ import annotations

import unittest

from c10s_synthetic_components import ContractError
from c10s_direct_zt_need_pre_z import (
    DirectZTNeedPreZStipulation, build_direct_zt_need_pre_z_census,
)


class DirectZTNeedPreZCensusTests(unittest.TestCase):
    RANDOMIZATION_AT = "2026-01-02T00:00:00Z"
    PACKAGES = {"U1": ("PKG-FOCAL-v1", "001"), "U2": ("PKG-FOCAL-v1", "001")}

    def rows(self):
        return (
            DirectZTNeedPreZStipulation(
                "U1", "B1-UE-1", "PKG-FOCAL-v1", "001",
                "B1-FOCAL-ADMISSION", "B1-SERVICE-SCOPE-001", True,
                "EXPLICIT_INCLUSION", "STIP-U1", "001",
                "2026-01-01T00:00:00Z", "RESERVED#U1", "a" * 64,
            ),
            DirectZTNeedPreZStipulation(
                "U2", "B1-UE-2", "PKG-FOCAL-v1", "001",
                "B1-FOCAL-ADMISSION", "B1-SERVICE-SCOPE-001", True,
                "EXPLICIT_EXCLUSION", "STIP-U2", "001",
                "2026-01-01T00:00:00Z", "RESERVED#U2", "b" * 64,
            ),
        )

    def build(self, rows=None, packages=None):
        return build_direct_zt_need_pre_z_census(
            census_id="DIRECT-ZT-NEED-CENSUS",
            census_version="001",
            stipulations=self.rows() if rows is None else rows,
            package_by_service_unit=self.PACKAGES if packages is None else packages,
            randomization_at=self.RANDOMIZATION_AT,
        )

    def test_explicit_truth_mapping_and_census_binary_support(self):
        result = self.build()
        self.assertEqual(result.truth_1_count, 1)
        self.assertEqual(result.truth_0_count, 1)
        self.assertEqual(result.truth_unknown_count, 0)
        self.assertEqual(
            tuple(row.need_truth_state for row in result.records), (1, 0),
        )
        self.assertEqual(result.visibility, "EVALUATOR_ONLY")
        result.validate_binary_support()

    def test_semantic_indeterminacy_is_preserved_as_question_mark(self):
        rows = list(self.rows())
        rows[1] = DirectZTNeedPreZStipulation(
            "U2", "B1-UE-2", "PKG-FOCAL-v1", "001",
            "B1-FOCAL-ADMISSION", "B1-SERVICE-SCOPE-001", False,
            "SEMANTICALLY_INDETERMINATE", "STIP-U2", "001",
            "2026-01-01T00:00:00Z", "RESERVED#U2", "b" * 64,
        )
        result = self.build(rows=tuple(rows))
        self.assertEqual((result.truth_1_count, result.truth_0_count, result.truth_unknown_count), (1, 0, 1))
        with self.assertRaisesRegex(ContractError, "validation cohort requires binary truth=1 and truth=0 support"):
            result.validate_binary_support()

    def test_absent_stipulation_is_not_relabelled_unknown(self):
        with self.assertRaisesRegex(ContractError, "exact package-bound service-unit support"):
            self.build(rows=self.rows()[:1])

    def test_exclusion_requires_closed_scope(self):
        rows = list(self.rows())
        rows[1] = DirectZTNeedPreZStipulation(
            "U2", "B1-UE-2", "PKG-FOCAL-v1", "001",
            "B1-FOCAL-ADMISSION", "B1-SERVICE-SCOPE-001", False,
            "EXPLICIT_EXCLUSION", "STIP-U2", "001",
            "2026-01-01T00:00:00Z", "RESERVED#U2", "b" * 64,
        )
        with self.assertRaisesRegex(ContractError, "closed B1-service objective scope"):
            self.build(rows=tuple(rows))

    def test_post_assignment_stipulation_is_rejected(self):
        rows = list(self.rows())
        rows[0] = DirectZTNeedPreZStipulation(
            "U1", "B1-UE-1", "PKG-FOCAL-v1", "001",
            "B1-FOCAL-ADMISSION", "B1-SERVICE-SCOPE-001", True,
            "EXPLICIT_INCLUSION", "STIP-U1", "001",
            "2026-01-03T00:00:00Z", "RESERVED#U1", "a" * 64,
        )
        with self.assertRaisesRegex(ContractError, "strictly before direct Z_T assignment"):
            self.build(rows=tuple(rows))

    def test_duplicate_ue_binding_is_rejected(self):
        rows = list(self.rows())
        rows[1] = DirectZTNeedPreZStipulation(
            "U2", "B1-UE-1", "PKG-FOCAL-v1", "001",
            "B1-FOCAL-ADMISSION", "B1-SERVICE-SCOPE-001", True,
            "EXPLICIT_EXCLUSION", "STIP-U2", "001",
            "2026-01-01T00:00:00Z", "RESERVED#U2", "b" * 64,
        )
        with self.assertRaisesRegex(ContractError, "one-to-one"):
            self.build(rows=tuple(rows))


if __name__ == "__main__":
    unittest.main()
