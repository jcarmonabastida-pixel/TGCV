"""Reserved, deterministic Need_preZ truth census for direct-Z_T C10-S.

This module implements the DEC-C10-095/096 truth-stipulation boundary only.
It does not generate Need stochastically, expose truth to the Analyzer, or
create the separate observable E1/E2 evidence/adjudication package.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Literal, Mapping, Sequence

from c10s_synthetic_components import ContractError, digest


def _aware_time(value: str, label: str) -> datetime:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except Exception as exc:
        raise ContractError(f"{label} must be an ISO-8601 timestamp") from exc
    if parsed.tzinfo is None:
        raise ContractError(f"{label} must be timezone-aware")
    return parsed


def _is_sha256(value: str) -> bool:
    return (
        isinstance(value, str) and len(value) == 64
        and all(char in "0123456789abcdef" for char in value)
    )


@dataclass(frozen=True)
class DirectZTNeedPreZStipulation:
    service_unit_id: str
    b1_ue_id: str
    package_id: str
    package_version: str
    focal_objective_id: str
    objective_scope_id: str
    scope_closed: bool
    stipulation_state: Literal[
        "EXPLICIT_INCLUSION", "EXPLICIT_EXCLUSION", "SEMANTICALLY_INDETERMINATE"
    ]
    stipulation_id: str
    stipulation_version: str
    stipulated_at: str
    source_ref: str
    source_sha256: str

    @property
    def need_truth_state(self) -> Literal[1, 0, "?"]:
        return {
            "EXPLICIT_INCLUSION": 1,
            "EXPLICIT_EXCLUSION": 0,
            "SEMANTICALLY_INDETERMINATE": "?",
        }[self.stipulation_state]

    def validate(
        self, *, expected_package: tuple[str, str], randomization_at: str,
    ) -> None:
        if not all((
            self.service_unit_id, self.b1_ue_id, self.package_id,
            self.package_version, self.focal_objective_id,
            self.objective_scope_id, self.stipulation_id,
            self.stipulation_version, self.source_ref,
        )):
            raise ContractError("Need_preZ stipulation identity, scope and source are mandatory")
        if (self.package_id, self.package_version) != expected_package:
            raise ContractError("Need_preZ stipulation package identity differs from the bound B1 service package")
        if type(self.scope_closed) is not bool:
            raise ContractError("Need_preZ objective scope closure must be explicit Boolean")
        if self.stipulation_state not in (
            "EXPLICIT_INCLUSION", "EXPLICIT_EXCLUSION", "SEMANTICALLY_INDETERMINATE"
        ):
            raise ContractError("unsupported Need_preZ stipulation state")
        if self.stipulation_state == "EXPLICIT_EXCLUSION" and not self.scope_closed:
            raise ContractError("Need_preZ truth=0 requires an affirmatively closed B1-service objective scope")
        if not _is_sha256(self.source_sha256):
            raise ContractError("Need_preZ reserved stipulation requires a lowercase SHA-256 source digest")
        if _aware_time(self.stipulated_at, "Need_preZ stipulation time") >= _aware_time(
            randomization_at, "direct Z_T randomization time"
        ):
            raise ContractError("Need_preZ stipulation must be fixed strictly before direct Z_T assignment")


@dataclass(frozen=True)
class DirectZTNeedPreZTruthCensus:
    census_id: str
    census_version: str
    visibility: str
    service_unit_ids: tuple[str, ...]
    b1_ue_ids: tuple[str, ...]
    records: tuple[DirectZTNeedPreZStipulation, ...]
    truth_1_count: int
    truth_0_count: int
    truth_unknown_count: int
    census_sha256: str

    def validate(self) -> None:
        if not self.census_id or not self.census_version:
            raise ContractError("Need_preZ census identity/version is mandatory")
        if self.visibility != "EVALUATOR_ONLY":
            raise ContractError("Need_preZ truth census must remain evaluator-only")
        if not self.records or len(self.records) != len(self.service_unit_ids):
            raise ContractError("Need_preZ census must cover every applicable service unit exactly once")
        if len(set(self.service_unit_ids)) != len(self.service_unit_ids):
            raise ContractError("Need_preZ census service-unit identities must be unique")
        if len(set(self.b1_ue_ids)) != len(self.b1_ue_ids):
            raise ContractError("Need_preZ B1/UE identities must be unique")
        if tuple(sorted(row.service_unit_id for row in self.records)) != self.service_unit_ids:
            raise ContractError("Need_preZ census records must bind the exact canonical service-unit order")
        if tuple(row.b1_ue_id for row in self.records) != self.b1_ue_ids:
            raise ContractError("Need_preZ census B1/UE order differs from its reserved records")
        counts = (
            sum(row.need_truth_state == 1 for row in self.records),
            sum(row.need_truth_state == 0 for row in self.records),
            sum(row.need_truth_state == "?" for row in self.records),
        )
        if counts != (self.truth_1_count, self.truth_0_count, self.truth_unknown_count):
            raise ContractError("Need_preZ census class counts differ from reserved truth records")
        payload = (
            self.census_id, self.census_version, self.visibility,
            self.service_unit_ids, self.b1_ue_ids, self.records, counts,
        )
        if digest(payload) != self.census_sha256:
            raise ContractError("Need_preZ census digest mismatch")

    def validate_binary_support(self) -> None:
        """Apply DEC-C10-096 only when this census is the designated validation cohort."""
        self.validate()
        if self.truth_1_count < 1 or self.truth_0_count < 1:
            raise ContractError("Need_preZ validation cohort requires binary truth=1 and truth=0 support")


def build_direct_zt_need_pre_z_census(
    *,
    census_id: str,
    census_version: str,
    stipulations: Sequence[DirectZTNeedPreZStipulation],
    package_by_service_unit: Mapping[str, tuple[str, str]],
    randomization_at: str,
) -> DirectZTNeedPreZTruthCensus:
    """Build the complete reserved truth census; no truth/evidence is imputed."""
    expected_units = set(package_by_service_unit)
    by_unit = {row.service_unit_id: row for row in stipulations}
    if len(by_unit) != len(stipulations) or set(by_unit) != expected_units:
        raise ContractError("Need_preZ stipulations must cover the exact package-bound service-unit support")
    records = tuple(by_unit[unit_id] for unit_id in sorted(expected_units))
    for row in records:
        row.validate(
            expected_package=package_by_service_unit[row.service_unit_id],
            randomization_at=randomization_at,
        )
    focal_objective_ids = {row.focal_objective_id for row in records}
    if len(focal_objective_ids) != 1:
        raise ContractError("Need_preZ census must bind one common focal B1 objective across the target context")
    b1_ue_ids = tuple(row.b1_ue_id for row in records)
    if len(set(b1_ue_ids)) != len(b1_ue_ids):
        raise ContractError("B1/UE-to-service-unit binding must be one-to-one within the direct Z_T roster")
    counts = (
        sum(row.need_truth_state == 1 for row in records),
        sum(row.need_truth_state == 0 for row in records),
        sum(row.need_truth_state == "?" for row in records),
    )
    provisional_payload = (
        census_id, census_version, "EVALUATOR_ONLY",
        tuple(sorted(expected_units)), b1_ue_ids, records, counts,
    )
    result = DirectZTNeedPreZTruthCensus(
        census_id, census_version, "EVALUATOR_ONLY",
        tuple(sorted(expected_units)), b1_ue_ids, records,
        counts[0], counts[1], counts[2], digest(provisional_payload),
    )
    result.validate()
    return result
