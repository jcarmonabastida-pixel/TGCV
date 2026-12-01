"""Observed-data-only estimator for the direct cluster-randomized Z_T design.

No evaluator truth, unobserved potential outcomes, hidden DGP fields or random
draws are accepted by this module. Variance estimation remains explicitly open
until the cluster randomization scheme is frozen.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Sequence

from c10s_synthetic_components import ContractError
from c10s_direct_zt_pipeline import DirectZTClusterAssignment


@dataclass(frozen=True)
class DirectZTObservedMemberOutcome:
    service_unit_id: str
    q_i: float
    v_cont_observed: float

    def validate(self) -> None:
        if not self.service_unit_id:
            raise ContractError("observed V_CONT outcome requires a service-unit identity")
        if not math.isfinite(self.q_i) or self.q_i <= 0:
            raise ContractError("q_X service-unit mass must be positive and finite")
        if not math.isfinite(self.v_cont_observed) or not 0 <= self.v_cont_observed <= 1:
            raise ContractError("observed V_CONT must be a finite value in [0,1]")


@dataclass(frozen=True)
class DirectZTObservedClusterRecord:
    assignment: DirectZTClusterAssignment
    member_outcomes: tuple[DirectZTObservedMemberOutcome, ...]

    def validate(self) -> None:
        self.assignment.validate()
        if not self.member_outcomes:
            raise ContractError("observed direct Z_T cluster record requires member outcomes")
        for row in self.member_outcomes:
            row.validate()
        ids = tuple(row.service_unit_id for row in self.member_outcomes)
        if len(set(ids)) != len(ids):
            raise ContractError("observed direct Z_T cluster member outcomes must be unique")
        if set(ids) != set(self.assignment.member_service_unit_ids):
            raise ContractError("observed member outcomes must cover the assigned cluster membership exactly")


@dataclass(frozen=True)
class DirectZTHTEstimate:
    design_id: str
    design_version: str
    replicate_id: str
    theta_t_hat: float
    q_x_total_mass: float
    cluster_count: int
    service_unit_count: int
    variance_status: str
    analyzer_information_firewall: str


def estimate_direct_zt_theta_t_ht(
    records: Sequence[DirectZTObservedClusterRecord],
) -> DirectZTHTEstimate:
    """Compute the q_X-weighted cluster Horvitz–Thompson point estimate.

    This point estimator does not claim an uncertainty interval. The variance
    procedure is deliberately withheld pending a frozen assignment/stratification
    design. All q_X masses remain at service-unit level and are aggregated once
    within their interference cluster.
    """
    if not records:
        raise ContractError("direct Z_T estimator requires at least one observed cluster")
    for record in records:
        record.validate()
    assignments = [row.assignment for row in records]
    design_ids = {(row.design_id, row.design_version, row.replicate_id) for row in assignments}
    if len(design_ids) != 1:
        raise ContractError("observed direct Z_T records must share one design and replicate identity")
    cluster_ids = [row.interference_cluster_id for row in assignments]
    if len(set(cluster_ids)) != len(cluster_ids):
        raise ContractError("direct Z_T estimator requires exactly one observed record per cluster")
    all_members = [
        member.service_unit_id for record in records for member in record.member_outcomes
    ]
    if len(set(all_members)) != len(all_members):
        raise ContractError("a service unit cannot appear in more than one randomized interference cluster")

    estimate = 0.0
    q_total = 0.0
    service_units = 0
    for record in records:
        assignment = record.assignment
        q_c = sum(member.q_i for member in record.member_outcomes)
        if not math.isfinite(q_c) or q_c <= 0:
            raise ContractError("cluster q_X mass must be positive and finite")
        y_c = sum(
            member.q_i * member.v_cont_observed for member in record.member_outcomes
        ) / q_c
        contribution = (
            q_c * y_c / assignment.p_c
            if assignment.z_t == 1
            else -q_c * y_c / (1.0 - assignment.p_c)
        )
        estimate += contribution
        q_total += q_c
        service_units += len(record.member_outcomes)

    design_id, design_version, replicate_id = next(iter(design_ids))
    return DirectZTHTEstimate(
        design_id=design_id,
        design_version=design_version,
        replicate_id=replicate_id,
        theta_t_hat=estimate,
        q_x_total_mass=q_total,
        cluster_count=len(records),
        service_unit_count=service_units,
        variance_status="NOT_SPECIFIED_PENDING_FROZEN_CLUSTER_DESIGN",
        analyzer_information_firewall="OBSERVED_CLUSTER_ASSIGNMENT_AND_VCONT_ONLY",
    )
