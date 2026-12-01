"""Observed-data-only HT accumulator for the direct cluster-randomized Z_T design.

The exact q_X weights are held by a restricted weighting component and are not
accepted by this accumulator or exposed to the Analyzer. The upstream weighting
component must provide the observed cluster sum Σ_i q_i·V_CONT_i. This module
never receives evaluator truth or unobserved potential outcomes.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Sequence

from c10s_synthetic_components import ContractError
from c10s_direct_zt_pipeline import DirectZTClusterAssignment


@dataclass(frozen=True)
class DirectZTObservedClusterContribution:
    assignment: DirectZTClusterAssignment
    qx_weighted_observed_vcont_mass: float
    weighting_provenance_ref: str
    observation_bundle_ref: str
    measurement_mode: str
    monitor_id: str
    monitor_version: str
    monitor_kernel_sha256: str
    grid_id: str
    grid_version: str
    inference_protocol_id: str
    inference_protocol_version: str
    confidence_level: float
    hoeffding_range_width_sum_sq: float
    range_bound_provenance_ref: str

    def validate(self) -> None:
        self.assignment.validate()
        if not math.isfinite(self.qx_weighted_observed_vcont_mass):
            raise ContractError("q_X-weighted observed V_CONT mass must be finite")
        if not 0 <= self.qx_weighted_observed_vcont_mass <= 1:
            raise ContractError("q_X-weighted observed V_CONT mass must lie in [0,1]")
        if not self.weighting_provenance_ref or not self.observation_bundle_ref:
            raise ContractError("weighted observed contribution requires weighting and observation provenance")
        if self.measurement_mode != "IDEAL_PERFECT_COMPLETE":
            raise ContractError("point HT input requires the explicitly ideal/complete interval S3 measurement mode")
        if not all((self.monitor_id, self.monitor_version, self.grid_id, self.grid_version)):
            raise ContractError("observed contribution requires monitor and interval-grid identity")
        if (self.inference_protocol_id, self.inference_protocol_version) != (
            "DIRECT-ZT-CLUSTER-HT-HOEFFDING", "001"
        ):
            raise ContractError("observed contribution requires the frozen direct Z_T inference protocol")
        if self.confidence_level != 0.95:
            raise ContractError("primary direct Z_T confidence level is fixed at 95 percent")
        if (not math.isfinite(self.hoeffding_range_width_sum_sq)
                or self.hoeffding_range_width_sum_sq <= 0):
            raise ContractError("Hoeffding range-width sum of squares must be finite and positive")
        if not self.range_bound_provenance_ref:
            raise ContractError("Hoeffding range-bound provenance is mandatory")
        if self.assignment.p_c != 0.5 or self.assignment.stratum_id != "UNSTRATIFIED":
            raise ContractError("primary direct Z_T protocol requires independent Bernoulli(0.5), unstratified cluster assignment")
        if (len(self.monitor_kernel_sha256) != 64
                or any(char not in "0123456789abcdef" for char in self.monitor_kernel_sha256)):
            raise ContractError("observed contribution requires the exact interval S3 kernel SHA-256")


@dataclass(frozen=True)
class DirectZTHTEstimate:
    design_id: str
    design_version: str
    replicate_id: str
    theta_t_hat: float
    cluster_count: int
    service_unit_count: int
    inference_status: str
    input_boundary: str
    confidence_level: float
    ci_lower: float
    ci_upper: float
    hoeffding_radius: float
    hoeffding_range_width_sum_sq: float
    inference_method: str
    inference_disposition: str


def estimate_direct_zt_theta_t_ht(
    records: Sequence[DirectZTObservedClusterContribution],
) -> DirectZTHTEstimate:
    """Compute HT from cluster assignment and preweighted observed outcome mass.

    For cluster c, the supplied mass is Σ_{i∈c} q_i·V_CONT,i(obs). The q_X
    weighting component is a separate restricted boundary; q_i and q_c are
    never passed into this function. Variance remains open until the actual
    independent Bernoulli(0.5) cluster randomization is frozen.
    """
    if not records:
        raise ContractError("direct Z_T estimator requires at least one observed cluster contribution")
    for record in records:
        record.validate()
    assignments = [row.assignment for row in records]
    identities = {(row.design_id, row.design_version, row.replicate_id) for row in assignments}
    if len(identities) != 1:
        raise ContractError("observed direct Z_T records must share one design and replicate identity")
    randomization_contracts = {
        (row.randomization_namespace, row.seed_commitment_sha256, row.cluster_roster_sha256)
        for row in assignments
    }
    if len(randomization_contracts) != 1:
        raise ContractError("observed direct Z_T assignments must share one seed commitment and exact cluster roster")
    measurement_contracts = {
        (row.measurement_mode, row.monitor_id, row.monitor_version,
         row.monitor_kernel_sha256, row.grid_id, row.grid_version)
        for row in records
    }
    inference_contracts = {
        (row.inference_protocol_id, row.inference_protocol_version,
         row.confidence_level, row.hoeffding_range_width_sum_sq,
         row.range_bound_provenance_ref)
        for row in records
    }
    if len(inference_contracts) != 1:
        raise ContractError("observed direct Z_T records must share one frozen inference envelope")
    if len(measurement_contracts) != 1:
        raise ContractError("observed direct Z_T contributions must share one ideal S3 monitor/kernel and interval grid")
    cluster_ids = [row.interference_cluster_id for row in assignments]
    if len(set(cluster_ids)) != len(cluster_ids):
        raise ContractError("direct Z_T estimator requires exactly one observed contribution per cluster")
    all_members = [
        member_id for assignment in assignments
        for member_id in assignment.member_service_unit_ids
    ]
    if len(set(all_members)) != len(all_members):
        raise ContractError("a service unit cannot appear in more than one randomized interference cluster")

    estimate = 0.0
    service_units = 0
    for record in records:
        assignment = record.assignment
        mass = record.qx_weighted_observed_vcont_mass
        estimate += (
            mass / assignment.p_c
            if assignment.z_t == 1
            else -mass / (1.0 - assignment.p_c)
        )
        service_units += len(assignment.member_service_unit_ids)

    design_id, design_version, replicate_id = next(iter(identities))
    _, _, confidence_level, range_width_sum_sq, _ = next(iter(inference_contracts))
    # Each cluster contribution lies in [-q_c/(1-p_c), q_c/p_c] because
    # the cluster potential outcome is a q_X-weighted mean in [0,1].
    # The restricted weighting boundary supplies Σ width_c², not q_c itself.
    radius = math.sqrt(
        0.5 * math.log(2.0 / (1.0 - confidence_level)) * range_width_sum_sq
    )
    ci_lower = max(-1.0, estimate - radius)
    ci_upper = min(1.0, estimate + radius)
    return DirectZTHTEstimate(
        design_id=design_id,
        design_version=design_version,
        replicate_id=replicate_id,
        theta_t_hat=estimate,
        cluster_count=len(records),
        service_unit_count=service_units,
        inference_status="FINITE_SAMPLE_HOEFFDING_95_CI",
        input_boundary="OBSERVED_CLUSTER_ASSIGNMENT_PLUS_RESTRICTED_QX_WEIGHTED_OUTCOME_MASS_AND_RANGE_ENVELOPE",
        confidence_level=confidence_level,
        ci_lower=ci_lower,
        ci_upper=ci_upper,
        hoeffding_radius=radius,
        hoeffding_range_width_sum_sq=range_width_sum_sq,
        inference_method="HOEFFDING_TWO_SIDED_FINITE_SAMPLE",
        inference_disposition=(
            "POSITIVE_INTERVAL" if ci_lower > 0 else
            "NEGATIVE_INTERVAL" if ci_upper < 0 else "INCLUDES_ZERO"
        ),
    )
